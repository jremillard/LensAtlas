# Miniature camera lens with Forbes surfaces, 6 elements, 2.706 mm, f/1.91

- lens: US12498545B2/embodiment-1
- source: US12498545B2
- example: Embodiment 1, tables 1, 2
- type: miniature camera lens
- elements: 6
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.706
- f_number: 1.91
- half_field_deg: 42.957
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small lens system". It has 6 elements
with 12 surfaces with Forbes Qcon polynomials up to order 30. The focal length is 2.706 mm at
f/1.91, with a half field of 42.957 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: 1.4197.
- Half field: 42.957 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1199 | 0.1573 | 1.535 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 2.0649 | 0.0421 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 1.3159 | 0.3975 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | -7.389 | 0.0718 | air | S5 in the patent, Forbes Qcon |
| 5 | -3.5406 | 0.1 | 1.67 / 19.4 | S6 in the patent, element 3, Forbes Qcon |
| 6 | infinity | 0.308 | air | S7 in the patent, Forbes Qcon |
| 7 | 1.6411 | 0.1039 | 1.67 / 19.4 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 1.8476 | 0.4178 | air | S9 in the patent, Forbes Qcon |
| 9 | 12.2632 | 0.491 | 1.5441 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | -0.6224 | 0.0594 | air | S11 in the patent, Forbes Qcon |
| 11 | -3.9286 | 0.14 | 1.535 / 56 | S12 in the patent, element 6, Forbes Qcon |
| 12 | 0.5125 | 0.1412 | air | S13 in the patent, Forbes Qcon |
| 13 | infinity | 0.11 | 1.5168 / 64.17 | S14 in the patent |
| 14 | infinity | 0.62 | air | S15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -27.3434 | 0.73 | -6.42401E-02 | 5.54240E-03 | 3.060472E-04 | -1.07669E-03 | -1.75150E-04 | -1.59503E-04 | -1.60543E-04 | -8.17499E-05 | -3.61336E-05 | 0 | 0 | 0 | 0 | 0 |
| 2 | 6.83977 | 0.738989 | -2.08364E-01 | 1.05262E-02 | -1.46624E-02 | -4.20141E-03 | -2.17066E-03 | -1.07398E-03 | -4.93826E-04 | -1.89463E-04 | -6.02364E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.64834 | 0.757518 | -1.25167E-01 | -1.70173E-02 | -2.15752E-02 | -6.59068E-03 | -3.42587E-03 | -1.47164E-03 | -5.21997E-04 | -1.71501E-04 | -5.32226E-05 | 0 | 0 | 0 | 0 | 0 |
| 4 | -40.2017 | 0.75 | -8.44660E-02 | -3.34258E-03 | -3.78845E-03 | -3.05783E-04 | 5.16650E-04 | 8.09348E-04 | 6.64208E-04 | 4.63741E-04 | 3.10170E-04 | 1.88053E-04 | 1.00787E-04 | 4.80312E-05 | 1.71679E-05 | 4.63084E-06 |
| 5 | 0 | 0.73 | -1.81601E-02 | 1.16324E-02 | -1.08913E-03 | 5.64648E-04 | -4.90189E-04 | -2.85522E-04 | -3.56287E-04 | -3.43586E-04 | -2.62174E-04 | -1.92724E-04 | -1.22709E-04 | -6.94257E-05 | -3.18438E-05 | -9.92269E-06 |
| 6 | -71.6111 | 0.833748 | -2.22981E-04 | -2.07430E-03 | -4.70635E-03 | 2.78446E-03 | 1.05363E-03 | 3.86771E-04 | -9.83859E-04 | -1.30394E-03 | -1.02300E-03 | -5.65535E-04 | -2.05367E-04 | -3.80397E-05 | 7.61425E-07 | 2.37904E-06 |
| 7 | -58.9305 | 0.729403 | -7.64768E-02 | -3.17475E-02 | -3.20432E-03 | -3.31435E-03 | -2.80094E-04 | -6.77790E-04 | -1.96108E-04 | -2.41336E-04 | -1.10992E-04 | -8.70864E-05 | -4.14322E-05 | -2.55120E-05 | -1.26075E-05 | -8.09740E-06 |
| 8 | 0 | 1.03743 | -3.95165E-01 | 1.59701E-01 | 2.37235E-02 | -2.86143E-02 | -9.33670E-03 | 1.85718E-02 | 1.17803E-02 | -4.51539E-03 | -6.63042E-03 | 1.85744E-03 | 7.38633E-03 | 6.18886E-03 | 2.63385E-03 | 5.25914E-04 |
| 9 | -85.8271 | 1.16732 | -7.22869E-01 | -2.86165E-02 | 4.85223E-02 | -1.85380E-02 | -1.10986E-02 | 2.52262E-02 | 2.10557E-02 | -1.01534E-02 | -2.46672E-02 | -1.56195E-02 | -2.45951E-03 | 2.57866E-03 | 1.73832E-03 | 3.78439E-04 |
| 10 | -8.85307 | 1.41667 | -4.25256E-02 | -4.50155E-02 | 1.10572E-02 | 1.61397E-02 | -1.57367E-02 | -4.23417E-03 | 7.42371E-03 | -2.61673E-04 | -2.35171E-03 | -9.02733E-04 | 6.04820E-04 | 3.87551E-04 | 4.52334E-05 | -6.48228E-05 |
| 11 | -94.222 | 1.70028 | -3.75179E-01 | 2.05800E-01 | -1.19034E-01 | 6.31997E-02 | -4.63762E-02 | 2.01064E-02 | 2.23548E-03 | -7.42149E-03 | 1.70470E-03 | 1.71961E-03 | -1.55480E-03 | -2.15609E-04 | 6.65963E-04 | -6.49240E-05 |
| 12 | -7.47071 | 2.10194 | -1.59911E+00 | 3.22295E-01 | 4.05956E-02 | 2.00158E-01 | 9.78422E-02 | 7.70551E-02 | -1.25958E-02 | -4.35006E-02 | -4.94939E-02 | -2.17704E-02 | -5.10572E-03 | 8.09247E-04 | 3.98128E-05 | 1.40938E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: paraxial focus from the last surface, compared with the printed distance to the image |  | 0.62 | mm | 0.02 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent prints neither focal length nor field angle for the lens. The half field here is
  calculated from the printed half height of the image, 2.52 mm, so that height is not among the
  expected values.
- At this angle the real chief ray, with its distortion, lands at about 2.55 mm; 2.52 mm belongs to
  about 42.1 degrees.
- The patent prints no F-number. The entrance pupil diameter is calculated from the printed
  semi-aperture of the stop surface.
- Table 2 repeats the radii and has two misprints there (1.84110 and -0.822449). The radii of table
  1 are used, with which the axis is sharp.
- A second AI compared the numbers with the source. What it found is corrected here: the index of
  the glass 1.5441, which had been cut to 1.544, and the entrance pupil.
