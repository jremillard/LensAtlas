# Microscope objective, 6 elements, 15.75 mm, NA 0.4

- lens: US6560032B2/embodiment-6
- source: US6560032B2
- example: Embodiment 6
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.75
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Liquid immersion lens system
and optical apparatus using the same". It has 6 elements with spherical surfaces only. The focal
length is 15.75 mm, the numerical aperture on the side of the specimen 0.4. The printed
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12.6.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.9246 | 2.8903 | 1.43389 / 95.15 | element 1, patent surface 12 |
| 2 | -13.6624 | 1.7142 | 1.61659 / 36.63 | element 2, patent surface 11 |
| 3 | -35.862 | 0.4782 | air | patent surface 10 |
| 4 | 15.9497 | 2.8006 | 1.48749 / 70.21 | element 3, patent surface 9 |
| 5 | 60.0985 | 19.9995 | air | patent surface 8 |
| 6 | 7.0917 | 3.0035 | 1.43389 / 95.15 | element 4, patent surface 7 |
| 7 | -9.4752 | 0.6899 | 1.57957 / 53.71 | element 5, patent surface 6 |
| 8 | -67.4687 | 0.0821 | air | patent surface 5 |
| 9 | 5.8244 | 3.8022 | 1.61659 / 36.63 | element 6, patent surface 4 |
| 10 | 3.568 | 0.503 | air | patent surface 3 |
| 11 | infinity | 1.0016 | 1.50378 / 66.81 | patent surface 2 |
| 12 | infinity | 0.261 | 1.51548 | patent surface 1, immersion oil |
| 13 | infinity | 0.17 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.75 | mm | 0.063 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.17 after the last surface: the paraxial focus is at -2.2285. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed working distance of 0.261 does not follow from the table. The paraxial focus is behind
  the last lens surface, inside the glass.
- The index of the cover glass is not printed next to the lens. 1.523 is the usual value. No
  expected value of the lens itself depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
