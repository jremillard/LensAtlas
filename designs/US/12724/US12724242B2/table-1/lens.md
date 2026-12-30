# Wide-angle lens, 8 elements, 5.937 mm, f/1.64

- lens: US12724242B2/table-1
- source: US12724242B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.937
- f_number: 1.64
- half_field_deg: 53.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAG OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
8 elements and 4 aspheric surfaces. The focal length is 5.937 mm at f/1.64, with a half field of
53.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.487 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 4.69 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -4.69 | air | printed place of the stop |
| 2 | -1953.929 | 0.388 | 1.5891 / 61.25 | 1 in the patent, element 1 |
| 3 | 4.385 | 1.653 | air | 2 in the patent |
| 4 | 29.476 | 1.162 | 1.7552 / 27.55 | 3 in the patent, element 2 |
| 5 | 72.748 | 3.768 | air | 4 in the patent |
| 6 | 19.469 | 3.809 | 1.6192 / 63.85 | 5 in the patent, element 3, asphere |
| 7 | -8.143 | 0.703 | air | 6 in the patent, asphere |
| 8 | 51.936 | 3.189 | 1.497 / 81.59 | 7 in the patent, element 4 |
| 9 | -10.89 | 0.107 | air | 8 in the patent |
| 10 | -14.525 | 0.542 | 1.7618 / 26.61 | 9 in the patent, element 5 |
| 11 | 17.706 | 0.541 | air | 10 in the patent |
| 12 | 23.167 | 2.627 | 1.8513 / 40.1 | 11 in the patent, element 6, asphere |
| 13 | -17.279 | 0.116 | air | 12 in the patent, asphere |
| 14 | 16.818 | 4.68 | 1.734 / 51.49 | 13 in the patent, element 7 |
| 15 | -17.208 | 0.108 | air | 14 in the patent |
| 16 | -16.743 | 0.915 | 1.8467 / 23.79 | 15 in the patent, element 8 |
| 17 | 16.359 | 1.873 | air | 16 in the patent |
| 18 | infinity | 0.9 | 1.5168 / 64.21 | 17 in the patent |
| 19 | infinity | 1.845 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 9.898 | -5.2643E-04 | -3.7881E-06 | 7.3542E-07 | -6.3346E-08 | 2.2864E-09 | -3.4393E-11 | 2.1856E-15 |
| 7 | 0.083998 | 4.4298E-05 | -3.8295E-06 | 6.1342E-07 | -2.8578E-08 | 7.2265E-10 | -6.4129E-12 | -4.6093E-15 |
| 12 | 9.2567 | -2.1889E-04 | 2.2568E-06 | -1.8671E-07 | 5.6985E-09 | -4.3425E-11 | 6.4076E-15 | 2.5096E-16 |
| 13 | -4.5949 | -2.205E-05 | -7.6684E-07 | 8.5361E-08 | -2.6389E-09 | 6.6962E-11 | 1.4775E-14 | 6.9632E-17 |

| surface | A18 | A20 |
|---|---|---|
| 6 | 1.1945E-16 | 2.8708E-18 |
| 7 | -1.9368E-16 | -6.7051E-18 |
| 12 | 2.6253E-18 | -1.3454E-19 |
| 13 | -2.4894E-18 | -3.329E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.937 | mm | 0.0237 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Corrected on 2026-12-30: the stop is 1.487 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 4.69 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent. At half to
  two thirds of the field the light spot is now 4.6 micrometers (rms radius); before, it was 272.
