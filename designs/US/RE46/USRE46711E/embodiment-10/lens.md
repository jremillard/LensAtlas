# Miniature camera lens, 7 elements, 4.88 mm, f/2.15

- lens: USRE46711E/embodiment-10
- source: USRE46711E
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 2.15
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.88 mm at f/2.15, with a
half field of 39.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.238 | air | stop |
| 2 | 2.54585 | 0.566 | 1.566 / 61.1 | element 1, asphere |
| 3 | 18.4573 | 0.254 | air | asphere |
| 4 | -67.4536 | 0.27 | 1.64 / 23.3 | element 2, asphere |
| 5 | 6.8966 | 0.238 | air | asphere |
| 6 | 14.0792 | 0.398 | 1.544 / 55.9 | element 3, asphere |
| 7 | 7.2544 | 0.05 | air | asphere |
| 8 | 3.3583 | 0.391 | 1.544 / 55.9 | element 4, asphere |
| 9 | 24.159 | 0.62 | air | asphere |
| 10 | -2.10166 | 0.3 | 1.64 / 23.3 | element 5, asphere |
| 11 | -3.0999 | 0.07 | air | asphere |
| 12 | 10.5584 | 0.838 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.96717 | 0.402 | air | asphere |
| 14 | 100 | 0.613 | 1.53 / 55.8 | element 7, asphere |
| 15 | 1.41847 | 0.84 | air | asphere |
| 16 | infinity | 0.25 | 1.517 / 64.2 |  |
| 17 | infinity | 0.278 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.261987 | -3.63978E-03 | -3.09516E-03 | 1.03902E-02 | -1.97431E-02 | 1.6007E-02 | -5.53229E-03 |
| 3 | 3 | -2.79071E-02 | 3.95639E-02 | -3.70198E-02 | -8.45516E-05 | 1.62255E-02 | -8.08778E-03 |
| 4 | 0 | -7.9506E-02 | 9.01905E-02 | -5.81773E-02 | 5.72088E-03 | 1.07101E-02 | -5.4479E-03 |
| 5 | -92.0422 | -5.548E-02 | 5.13235E-02 | -2.76094E-02 | 7.40557E-03 | -2.37428E-03 | 5.2035E-04 |
| 6 | -2.83188 | -2.96051E-02 | -1.77213E-02 | 7.58927E-03 | -6.43235E-04 | 0 | 0 |
| 7 | 0.62236 | -5.49905E-02 | 1.85625E-03 | -6.56285E-03 | 1.09821E-03 | 0 | 0 |
| 8 | -19.5196 | -3.10114E-02 | -1.91982E-02 | 5.12567E-03 | -7.72213E-04 | -1.17845E-03 | 4.6865E-04 |
| 9 | -20 | -2.6112E-02 | -2.68191E-02 | 8.18832E-03 | 2.0936E-04 | -3.85316E-04 | 1.37346E-04 |
| 10 | -1.44416 | 1.05443E-01 | -1.26072E-01 | 6.70012E-02 | -2.77086E-02 | 8.16094E-03 | -1.0529E-03 |
| 11 | -7.00358 | 2.78749E-02 | -4.36409E-02 | 2.00423E-02 | -7.2567E-03 | 1.75013E-03 | -1.58397E-04 |
| 12 | 2.44764 | -4.43411E-02 | 2.32256E-02 | -6.704E-03 | 6.2204E-04 | 3.43416E-05 | -8.28303E-06 |
| 13 | -7.56032 | -2.4927E-02 | 1.35465E-03 | 6.97483E-03 | -2.49613E-03 | 3.37937E-04 | -1.7124E-05 |
| 14 | -1 | -7.10947E-02 | 1.19834E-02 | -2.89486E-04 | -4.57341E-05 | -2.1036E-06 | 3.65101E-07 |
| 15 | -5.83393 | -2.94847E-02 | 5.0495E-03 | -5.66326E-04 | 3.60309E-05 | -1.42065E-06 | 2.88039E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.15 | mm | 0.0412 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.77 | mm | 0.0782 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -28.08 | mm | 0.225 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.12 | mm | 0.057 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.56 | mm | 0.0925 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00027 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.72 | mm | 0.0218 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
