# Microscope objective, 15 elements, 5.013 mm, NA 1.15

- lens: US8199408B2/table-3
- source: US8199408B2
- example: Table 3
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.013
- numerical_aperture: 1.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 15 elements with spherical surfaces only. The focal length is 5.013 mm, the numerical
aperture on the side of the specimen 1.15. The printed magnification is 39.9. It is an immersion
objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.53.
- Field: image heights up to 0.2757.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.47184 | 3.1 | 1.83481 / 42.7 | element 1, patent surface 23 |
| 2 | 36.64293 | 4.077 | 1.56384 / 60.7 | element 2, patent surface 22 |
| 3 | 4.90844 | 3.623 | air | patent surface 21 |
| 4 | -5.56244 | 5.511 | 1.56384 / 60.7 | element 3, patent surface 20 |
| 5 | 50 | 4.1 | 1.43425 / 95 | element 4, patent surface 19 |
| 6 | -7.68165 | 0.15 | air | patent surface 18 |
| 7 | -10.84608 | 1 | 1.816 / 46.6 | element 5, patent surface 17 |
| 8 | 22.50935 | 6.2 | 1.43385 / 95.3 | element 6, patent surface 16 |
| 9 | -10.76207 | 0.15 | air | patent surface 15 |
| 10 | 16.52039 | 8.1 | 1.43385 / 95.3 | element 7, patent surface 14 |
| 11 | -11.70822 | 1 | 1.816 / 46.6 | element 8, patent surface 13 |
| 12 | -41.25503 | 1.1 | air | patent surface 12 |
| 13 | 18.27314 | 7 | 1.43385 / 95.3 | element 9, patent surface 11 |
| 14 | -20.0337 | 1 | 1.816 / 46.6 | element 10, patent surface 10 |
| 15 | -37.39913 | 0.15 | air | patent surface 9 |
| 16 | 16.91853 | 8 | 1.49782 / 82.5 | element 11, patent surface 8 |
| 17 | -11.51758 | 1 | 1.51742 / 52.4 | element 12, patent surface 7 |
| 18 | -451.83977 | 0.15 | air | patent surface 6 |
| 19 | 6.82271 | 2.9 | 1.5924 / 68.3 | element 13, patent surface 5 |
| 20 | 8.24295 | 0.1 | air | patent surface 4 |
| 21 | 3.94616 | 3.739 | 1.83481 / 42.7 | element 14, patent surface 3 |
| 22 | 2 | 0.6 | 1.4585 / 67.8 | element 15, patent surface 2 |
| 23 | 100 | 0.6 | 1.33249 / 55.97 | patent surface 1, water |
| 24 | infinity | 0.17 | 1.52216 / 58.8 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.013 | mm | 0.0201 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 39.9: not a property of the lens alone, because it depends on the tube length or
  tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 22 and a magnification of 39.9.
