# Miniature camera lens with Forbes surfaces, 6 elements, 2.706 mm, f/1.9

- lens: US12498545B2/embodiment-4
- source: US12498545B2
- example: Embodiment 4, tables 7, 8
- type: miniature camera lens
- elements: 6
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.706
- f_number: 1.9
- half_field_deg: 42.962
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small lens system". It has 6 elements
with 12 surfaces with Forbes Qcon polynomials up to order 30. The focal length is 2.706 mm at f/1.9,
with a half field of 42.962 degrees.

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
- Entrance pupil diameter: 1.4213.
- Half field: 42.9618 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1555 | 0.1598 | 1.535 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 2.0997 | 0.05 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 1.3069 | 0.3895 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | -9.0425 | 0.0763 | air | S5 in the patent, Forbes Qcon |
| 5 | -3.8328 | 0.1 | 1.68 / 18.5 | S6 in the patent, element 3, Forbes Qcon |
| 6 | infinity | 0.3084 | air | S7 in the patent, Forbes Qcon |
| 7 | 1.6475 | 0.1059 | 1.67 / 19.4 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 1.8441 | 0.4125 | air | S9 in the patent, Forbes Qcon |
| 9 | 10.9167 | 0.4886 | 1.5441 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | -0.6254 | 0.0588 | air | S11 in the patent, Forbes Qcon |
| 11 | -3.7977 | 0.14 | 1.535 / 56 | S12 in the patent, element 6, Forbes Qcon |
| 12 | 0.515 | 0.1404 | air | S13 in the patent, Forbes Qcon |
| 13 | infinity | 0.11 | 1.5168 / 64.17 | S14 in the patent |
| 14 | infinity | 0.62 | air | S15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -27.2644 | 0.73 | -6.39040E-02 | 5.56078E-03 | 3.78078E-04 | -9.88355E-04 | -1.95461E-04 | -1.62396E-04 | -1.48140E-04 | -7.56359E-05 | -2.98114E-05 | 0 | 0 | 0 | 0 | 0 |
| 2 | 7.00902 | 0.738989 | -2.03624E-01 | 1.12744E-02 | -1.28015E-02 | -3.59552E-03 | -1.77879E-03 | -8.71967E-04 | -3.90736E-04 | -1.45744E-04 | -4.23925E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.59656 | 0.755296 | -1.29688E-01 | -1.82959E-02 | -2.06562E-02 | -6.45011E-03 | -3.09088E-03 | -1.31365E-03 | -4.55351E-04 | -1.44561E-04 | -4.08411E-05 | 0 | 0 | 0 | 0 | 0 |
| 4 | 3.14762 | 0.75 | -8.67654E-02 | -4.45082E-03 | -4.46481E-03 | -9.54623E-04 | 2.44207E-04 | 5.46931E-04 | 4.66925E-04 | 3.41349E-04 | 2.30447E-04 | 1.48934E-04 | 8.13987E-05 | 4.37838E-05 | 1.81562E-05 | 6.96271E-06 |
| 5 | 0 | 0.73 | -1.93628E-02 | 1.22913E-02 | -1.23561E-03 | 5.88664E-04 | -6.49225E-04 | -4.02343E-04 | -4.03333E-04 | -3.51567E-04 | -2.52423E-04 | -1.71712E-04 | -1.03088E-04 | -5.48662E-05 | -2.40155E-05 | -7.18929E-06 |
| 6 | -71.6111 | 0.833748 | 8.45893E-04 | 8.75718E-04 | -4.18074E-03 | 2.41670E-03 | 4.85702E-04 | 2.40057E-04 | -8.29957E-04 | -1.07345E-03 | -8.76324E-04 | -5.45910E-04 | -2.59425E-04 | -9.15981E-05 | -2.39356E-05 | -2.01962E-06 |
| 7 | -58.9305 | 0.731049 | -7.73940E-02 | -3.14930E-02 | -3.33044E-03 | -3.20365E-03 | -1.81726E-04 | -6.09423E-04 | -1.46147E-04 | -2.09242E-04 | -8.94256E-05 | -7.35684E-05 | -3.14298E-05 | -1.87159E-05 | -8.96997E-06 | -6.11971E-06 |
| 8 | 0 | 1.03713 | -3.94166E-01 | 1.61179E-01 | 2.36765E-02 | -2.84676E-02 | -9.73164E-03 | 1.85792E-02 | 1.20662E-02 | -4.43702E-03 | -6.75750E-03 | 1.81340E-03 | 7.54686E-03 | 6.39952E-03 | 2.75197E-03 | 5.53239E-04 |
| 9 | -85.8271 | 1.16732 | -7.39227E-01 | -2.89531E-02 | 4.62978E-02 | -1.97635E-02 | -1.04122E-02 | 2.51857E-02 | 2.05683E-02 | -1.00706E-02 | -2.41277E-02 | -1.55816E-02 | -3.20946E-03 | 1.71453E-03 | 1.28051E-03 | 2.72123E-04 |
| 10 | -8.83088 | 1.41667 | -2.36669E-02 | -4.32083E-02 | 1.01348E-02 | 1.45875E-02 | -1.41109E-02 | -4.13173E-03 | 8.14856E-03 | -8.73629E-04 | -2.01506E-03 | -4.20937E-04 | 5.53002E-04 | 2.49185E-04 | 2.32626E-05 | -6.09468E-05 |
| 11 | -94.222 | 1.70028 | -3.67676E-01 | 2.06744E-01 | -1.17615E-01 | 6.35640E-02 | -4.55574E-02 | 2.05957E-02 | 1.98464E-03 | -7.96291E-03 | 3.04552E-03 | 1.18736E-03 | -1.51974E-03 | 1.49377E-05 | 5.85408E-04 | -1.24345E-04 |
| 12 | -7.41844 | 2.10194 | -1.61151E+00 | 3.37107E-01 | 5.09139E-02 | 2.03080E-01 | 9.57299E-02 | 7.46232E-02 | -1.62844E-02 | -4.50587E-02 | -4.79432E-02 | -1.99236E-02 | -4.08778E-03 | 1.22238E-03 | 4.43502E-04 | 3.06414E-04 |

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
- **Misprints corrected**: surface 12 (S13 in the patent), Q1 (order 6): 3.37107E-07 is printed,
  3.37107E-01 is used. With the printed numbers the light does not focus; with these it does.
- A second AI compared the numbers with the source. What it found is corrected here: the index of
  the glass 1.5441, which had been cut to 1.544, and the entrance pupil.
