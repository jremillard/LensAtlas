# Zoom lens, 16 elements, 82 to 196 mm, f/2.88

- lens: US5309284A/embodiment-1
- source: US5309284A
- example: Embodiment 1, table 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 2.88
- half_field_deg: 15.13 to 6.14
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture telephoto zoom lens". It
has 16 elements with spherical surfaces only. The focal length is 82 to 196 mm at f/2.88, with a
half field of 15.13 to 6.14 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d14 | d19 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82 | 2.88 | 15.13 | 11.0637 | 0.6383 | 2.7881 | 26.5587 | 17.2143 | 54.4445 |
| 2 | 196 | 2.88 | 6.14 | 11.0637 | 0.6383 | 39.4226 | 2.8671 | 4.2714 | 54.4445 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.657 | 8.5 | 1.49782 / 82.6 | element 1 |
| 2 | -554.205 | d2 | air |  |
| 3 | 72.341 | 3.5 | 1.80458 / 25.5 | element 2 |
| 4 | 54.342 | 11.5 | 1.49782 / 82.6 | element 3 |
| 5 | 551.732 | d5 | air |  |
| 6 | 710.722 | 3 | 1.54814 / 45.9 | element 4 |
| 7 | 168.916 | d7 | air |  |
| 8 | -213.443 | 2 | 1.56384 / 60.8 | element 5 |
| 9 | 46.868 | 5 | air |  |
| 10 | -102.959 | 2 | 1.64 / 60 | element 6 |
| 11 | 39.173 | 5.6 | 1.7847 / 26.1 | element 7 |
| 12 | 4071.027 | 2.5 | air |  |
| 13 | -78.039 | 2.5 | 1.64 / 60 | element 8 |
| 14 | 255.373 | d14 | air |  |
| 15 | 141.217 | 5 | 1.51835 / 60.3 | element 9 |
| 16 | -86.876 | 0.2 | air |  |
| 17 | 248.806 | 7 | 1.56384 / 60.8 | element 10 |
| 18 | -44.214 | 2.3 | 1.75692 / 31.7 | element 11 |
| 19 | -185.331 | d19 | air |  |
| 20 | 33.918 | 7 | 1.49782 / 82.6 | element 12 |
| 21 | 321.251 | 0.2 | air |  |
| 22 | 41.811 | 5 | 1.5168 / 64.1 | element 13 |
| 23 | 132.311 | 1 | air |  |
| 24 | 373.718 | 3 | 1.80384 / 33.9 | element 14 |
| 25 | 37.137 | 19.22 | air |  |
| 26 | 72.857 | 5.5 | 1.64831 / 33.8 | element 15 |
| 27 | -67.772 | 5.26 | air |  |
| 28 | -31.71 | 3 | 1.79668 / 45.4 | element 16 |
| 29 | -84.533 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | Embodiment 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 54.4445 | mm | 0.492 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | Embodiment 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 54.4445 | mm | 1.176 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the third and the fourth lens group. The space there
  changes with zooming and the place is not printed; surface 20, the front of the fourth group, is
  taken.
- Misprint corrected: the space d2 at 82 mm is printed as 1.0637 and taken as 11.0637, the same as
  at 196 mm. As printed the focal length is 77.5 and not 82.0.
- Misprint corrected: the index of surface 3 is printed as 2.80458 and taken as 1.80458, the same
  glass as in embodiments 2 and 3. With both corrections the printed focal lengths and image
  distances follow.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0049 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
