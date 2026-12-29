# Microscope objective, 13 elements, 2.79 mm, NA 1.4

- lens: US6560032B2/lens-5
- source: US6560032B2
- example: Lens table 9 of the patent
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Liquid immersion lens system
and optical apparatus using the same". It has 13 elements with spherical surfaces only. The focal
length is 2.79 mm, the numerical aperture on the side of the specimen 1.4. The printed magnification
is 60. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.812.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.0653 | 3.525 | 1.7495 / 35.27 | element 1, patent surface 19 |
| 2 | -10.7669 | 2.0011 | 1.81554 / 44.36 | element 2, patent surface 18 |
| 3 | 3.5474 | 2.2048 | air | patent surface 17 |
| 4 | -3.1896 | 4.0078 | 1.52682 / 51.13 | element 3, patent surface 16 |
| 5 | 14.1265 | 4.3074 | 1.497 / 81.61 | element 4, patent surface 15 |
| 6 | -6.4196 | 0.1024 | air | patent surface 14 |
| 7 | 12270 | 1.1831 | 1.52682 / 51.13 | element 5, patent surface 13 |
| 8 | 7.4278 | 7.0111 | 1.43389 / 95.15 | element 6, patent surface 12 |
| 9 | -7.3882 | 1.4027 | 1.6134 / 43.84 | element 7, patent surface 11 |
| 10 | -15.5102 | 0.12 | air | patent surface 10 |
| 11 | 10.625 | 6.708 | 1.43389 / 95.15 | element 8, patent surface 9 |
| 12 | -10.5617 | 1.5113 | 1.65412 / 39.7 | element 9, patent surface 8 |
| 13 | 7.9253 | 6.0081 | 1.6583 / 57.33 | element 10, patent surface 7 |
| 14 | -23.8819 | 0.0983 | air | patent surface 6 |
| 15 | 6.192 | 3.0042 | 1.617 / 62.8 | element 11, patent surface 5 |
| 16 | 11.3443 | 0.081 | air | patent surface 4 |
| 17 | 3.4197 | 3.7352 | 1.883 / 40.78 | element 12, patent surface 3 |
| 18 | 1.7503 | 0.5907 | 1.51633 / 64.15 | element 13, patent surface 2 |
| 19 | infinity | 0.141 | 1.51548 | patent surface 1, immersion oil |
| 20 | infinity | 0.17 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.17 after the last surface: the paraxial focus is at 0.099348. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover glass is not printed next to the lens. 1.523 is the usual value. No
  expected value of the lens itself depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
