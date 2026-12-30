# Zoom lens, 21 elements, 9.5 to 104.5 mm, f/1.7

- lens: US5583700A/example-5
- source: US5583700A
- example: Example 5, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 9.5 to 104.5
- f_number: 1.7
- half_field_deg: 30.05 to 3.02
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 21 elements and one
aspheric surface. The focal length is 9.5 to 104.5 mm at f/1.7, with a half field of 30.05 to 3.02
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 1.7 | 30.05 | 0.65 | 36.57 | 7.5 | 8.244597 |
| 2 | 15.2 | 1.7 | not given | 13.27 | 21.99 | 9.47 | 8.245874 |
| 3 | 30.04 | 1.7 | not given | 26.56 | 7.17 | 10.99 | 8.249591 |
| 4 | 57.95 | 1.7 | not given | 35.31 | 0.82 | 8.6 | 8.244591 |
| 5 | 104.5 | 1.7 | 3.015 | 40.29 | 3.2 | 1.24 | 8.233275 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 909.5 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 100.71 | 4.08 | air |  |
| 3 | 195.83 | 9.04 | 1.43496 / 95.1 | element 2 |
| 4 | -155.81 | 0.15 | air |  |
| 5 | 79.12 | 11.26 | 1.49845 / 81.6 | element 3 |
| 6 | -212.24 | 0.15 | air |  |
| 7 | 51.91 | 7.11 | 1.69979 / 55.5 | element 4 |
| 8 | 118 | d8 | air |  |
| 9 | 96.71 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 22.19 | 3.86 | air |  |
| 11 | -126.84 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | 59.53 | 4.48 | air |  |
| 13 | -19.14 | 0.8 | 1.77621 / 49.6 | element 7 |
| 14 | 69.53 | 4.23 | 1.85501 / 23.9 | element 8 |
| 15 | -31.96 | d15 | air | asphere |
| 16 | -30.49 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 40.95 | 3.54 | 1.81265 / 25.4 | element 10 |
| 18 | -665.19 | d18 | air |  |
| 19 | infinity | 1.99 | air | stop |
| 20 | 178.66 | 5.35 | 1.72794 / 38 | element 11 |
| 21 | -31 | 0.1 | air |  |
| 22 | 69.61 | 6.43 | 1.50014 / 65 | element 12 |
| 23 | -25.03 | 1.4 | 1.88814 / 40.8 | element 13 |
| 24 | -358.92 | 0.1 | air |  |
| 25 | 50.13 | 7.4 | 1.51356 / 51 | element 14 |
| 26 | -24.35 | 1.5 | 1.80811 / 46.6 | element 15 |
| 27 | 80.52 | 20.29 | air |  |
| 28 | 195.02 | 7.98 | 1.48915 / 70.2 | element 16 |
| 29 | -34.86 | 0.15 | air |  |
| 30 | -11249.89 | 1.5 | 1.83932 / 37.2 | element 17 |
| 31 | 36.13 | 6.95 | 1.48915 / 70.2 | element 18 |
| 32 | -140.23 | 0.15 | air |  |
| 33 | 307.31 | 6.18 | 1.51314 / 60.5 | element 19 |
| 34 | -39.2 | 1.4 | 1.83932 / 37.2 | element 20 |
| 35 | -61.91 | 0.15 | air |  |
| 36 | 50.12 | 5.76 | 1.48915 / 70.2 | element 21 |
| 37 | -162.77 | 3.4 | air |  |
| 38 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 15 | 0 | 3.246E-11 | -1.102E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 15.2 | mm | 0.0608 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 30.04 | mm | 0.12 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 57.95 | mm | 0.232 | printed | lens table of Example 5 in text.md |
| f_5 | focal length | position 5 | 104.5 | mm | 0.418 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the index of surface 31 is printed as 2.48915 and taken as 1.48915. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Index: the patent does not say for which light it is. The glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.81265 / 25.4 is the glass with 1.80519
  at the d line.
- The aspheric table was missing here and was added from the text of the patent.
