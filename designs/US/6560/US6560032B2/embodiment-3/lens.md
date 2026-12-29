# Microscope objective, 4 elements, 17.96 mm, NA 0.25

- lens: US6560032B2/embodiment-3
- source: US6560032B2
- example: Embodiment 3
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.96
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Liquid immersion lens system
and optical apparatus using the same". It has 4 elements with spherical surfaces only. The focal
length is 17.96 mm, the numerical aperture on the side of the specimen 0.25. The printed
magnification is 10. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.98.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0632 | 3.6828 | 1.61484 / 51.17 | element 1, patent surface 6 |
| 2 | -11.159 | 3.4826 | 1.7552 / 27.51 | element 2, patent surface 5 |
| 3 | -47.0615 | 13.7427 | air | patent surface 4 |
| 4 | 10.2914 | 3.1074 | 1.66755 / 41.93 | element 3, patent surface 3 |
| 5 | -4.3675 | 2.6191 | 1.834 / 37.17 | element 4, patent surface 2 |
| 6 | -100 | 0.294 | 1.51548 | patent surface 1, immersion oil |
| 7 | infinity | 0.17 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.96 | mm | 0.0718 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.00899 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover glass is not printed next to the lens. 1.523 is the usual value. No
  expected value of the lens itself depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
