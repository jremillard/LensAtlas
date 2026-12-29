# Microscope objective, 18 elements, 3.001 mm, NA 1.4

- lens: US6501603B2/embodiment-5
- source: US6501603B2
- example: Embodiment 5
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.001
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens". It
has 18 elements with spherical surfaces only. The focal length is 3.001 mm, the numerical aperture
on the side of the specimen 1.4. The printed magnification is 60. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.4028.
- Field: image heights up to 0.2208.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0608 | 8.7151 | 1.74 / 31.71 | element 1, patent surface 28 |
| 2 | -19.6332 | 2.6782 | 1.58313 / 59.38 | element 2, patent surface 27 |
| 3 | 4.2338 | 1.7 | air | patent surface 26 |
| 4 | -4.6453 | 0.6326 | 1.6445 / 40.82 | element 3, patent surface 25 |
| 5 | 5.7731 | 7.5241 | 1.497 / 81.54 | element 4, patent surface 24 |
| 6 | -9.4998 | 0.1 | air | patent surface 23 |
| 7 | 10.7338 | 3 | 1.497 / 81.54 | element 5, patent surface 22 |
| 8 | -19.1157 | 0.1 | air | patent surface 21 |
| 9 | 93.3387 | 2.9575 | 1.56907 / 71.3 | element 6, patent surface 20 |
| 10 | -9.6911 | 1.1499 | 1.52944 / 51.72 | element 7, patent surface 19 |
| 11 | 6.4476 | 1.9 | air | patent surface 18 |
| 12 | -9.8227 | 3.9438 | 1.52944 / 51.72 | element 8, patent surface 17 |
| 13 | 50 | 2.3557 | 1.497 / 81.54 | element 9, patent surface 16 |
| 14 | -14.2362 | 0.14 | air | patent surface 15 |
| 15 | 42.6139 | 5.6861 | 1.497 / 81.54 | element 10, patent surface 14 |
| 16 | -5.8324 | 1.602 | 1.6445 / 40.82 | element 11, patent surface 13 |
| 17 | -45.6989 | 0.2 | air | patent surface 12 |
| 18 | 15.3973 | 6.0818 | 1.43875 / 94.99 | element 12, patent surface 11 |
| 19 | -12.1793 | 1.4172 | 1.6134 / 43.84 | element 13, patent surface 10 |
| 20 | 13.3867 | 6 | 1.497 / 81.61 | element 14, patent surface 9 |
| 21 | -13.4453 | 0.1 | air | patent surface 8 |
| 22 | 20.9203 | 1.7656 | 1.497 / 81.54 | element 15, patent surface 7 |
| 23 | -418.2838 | 0.14 | air | patent surface 6 |
| 24 | 15.1425 | 2.7835 | 1.56907 / 71.3 | element 16, patent surface 5 |
| 25 | 46.8838 | 0.14 | air | patent surface 4 |
| 26 | 4.2351 | 5.6845 | 1.883 / 40.78 | element 17, patent surface 3 |
| 27 | 1.8293 | 0.25 | 1.51633 / 64.15 | element 18, patent surface 2 |
| 28 | infinity | 0.138 | 1.515 / 43.1 | patent surface 1, immersion oil |
| 29 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.001 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 13.25, at a magnification of
  60, and the light is traced backwards here.
