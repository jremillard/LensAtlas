# Miniature camera lens with Forbes surfaces, 6 elements, 2.757 mm, f/1.97

- lens: US12498545B2/embodiment-5
- source: US12498545B2
- example: Embodiment 5, tables 9, 10
- type: miniature camera lens
- elements: 6
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.757
- f_number: 1.97
- half_field_deg: 42.432
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small lens system". It has 6 elements
with 12 surfaces with Forbes Qcon polynomials up to order 30. The focal length is 2.757 mm at
f/1.97, with a half field of 42.432 degrees.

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
- Entrance pupil diameter: 1.4024.
- Half field: 42.4317 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5665 | 0.1 | 1.535 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 2.5316 | 0.1402 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 1.5034 | 0.4054 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | -3.807 | 0.05 | air | S5 in the patent, Forbes Qcon |
| 5 | -2.7664 | 0.1 | 1.634 / 23.9 | S6 in the patent, element 3, Forbes Qcon |
| 6 | infinity | 0.3706 | air | S7 in the patent, Forbes Qcon |
| 7 | 1.9422 | 0.1432 | 1.67 / 19.4 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 1.8553 | 0.3812 | air | S9 in the patent, Forbes Qcon |
| 9 | -35.6526 | 0.5854 | 1.5441 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | -0.5939 | 0.1304 | air | S11 in the patent, Forbes Qcon |
| 11 | -2.0563 | 0.155 | 1.535 / 56 | S12 in the patent, element 6, Forbes Qcon |
| 12 | 0.6705 | 0.2086 | air | S13 in the patent, Forbes Qcon |
| 13 | infinity | 0.11 | 1.5168 / 64.17 | S14 in the patent |
| 14 | infinity | 0.62 | air | S15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -23.7779 | 0.73 | -5.86410E-02 | 6.49956E-03 | -2.25191E-04 | -2.28233E-04 | -4.43910E-05 | -2.53898E-05 | -2.62750E-05 | -1.42030E-05 | -3.39146E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | 10.4358 | 0.738989 | -1.41920E-01 | 4.49876E-03 | -5.43242E-03 | -1.84453E-03 | -7.79747E-04 | -3.01949E-04 | -1.08136E-04 | -3.10891E-05 | -2.98454E-06 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2.26568 | 0.797574 | -1.10205E-01 | -8.60403E-03 | -1.92665E-03 | 9.72392E-04 | 4.38860E-04 | 6.08166E-05 | -2.50872E-05 | -1.59548E-05 | -1.47601E-06 | 0 | 0 | 0 | 0 | 0 |
| 4 | 3.931 | 0.75 | -6.64293E-02 | 6.56438E-03 | 1.85458E-03 | 1.22654E-03 | 7.69523E-04 | 6.19732E-04 | 4.53532E-04 | 3.48044E-04 | 2.62272E-04 | 1.75640E-04 | 1.04776E-04 | 6.21666E-05 | 2.96862E-05 | 8.46607E-06 |
| 5 | 0 | 0.73 | -1.33968E-02 | -5.57399E-04 | -3.95848E-05 | -5.93191E-04 | -6.17865E-04 | -2.70936E-04 | -2.57103E-04 | -1.54472E-04 | -9.10031E-05 | -4.11271E-05 | -2.10959E-05 | 2.91776E-08 | 6.24390E-06 | 4.43905E-06 |
| 6 | -71.6111 | 0.833748 | -4.57007E-03 | -1.43926E-02 | 1.78779E-03 | 1.71928E-03 | 2.34620E-04 | -8.17030E-04 | -1.34881E-03 | -9.62491E-04 | -4.37762E-04 | -5.19885E-05 | 8.95024E-05 | 7.97042E-05 | 2.59259E-05 | 2.25568E-06 |
| 7 | -58.9305 | 0.806072 | -5.27073E-02 | -1.45725E-02 | 2.60277E-03 | -1.26662E-03 | -1.22208E-06 | -3.34624E-04 | -3.79696E-05 | -5.11682E-05 | -6.72900E-06 | -5.36903E-06 | -4.20343E-06 | 9.79347E-07 | -2.67725E-06 | 1.49342E-06 |
| 8 | 0 | 1.03743 | -3.27924E-01 | 6.48724E-02 | 1.11891E-02 | 1.68465E-03 | 4.32001E-04 | 4.05681E-03 | 3.43855E-03 | 2.53617E-03 | 1.96341E-03 | 1.79504E-03 | 1.34916E-03 | 7.88490E-04 | 3.08982E-04 | 7.60412E-05 |
| 9 | -85.8271 | 1.16732 | -5.91336E-01 | -1.06900E-01 | 1.54030E-02 | 1.20446E-02 | 5.03337E-03 | 1.48765E-02 | 1.03200E-02 | -5.38945E-03 | -1.79516E-02 | -1.67127E-02 | -9.23539E-03 | -3.08156E-03 | -5.10937E-04 | 1.08446E-05 |
| 10 | -5.88401 | 1.41667 | -4.96675E-01 | 7.54605E-02 | 6.81671E-02 | 4.83195E-02 | 1.83575E-02 | -1.01187E-03 | -2.09240E-02 | -1.64999E-02 | 2.50748E-03 | 1.53515E-02 | 1.41096E-02 | 7.43850E-03 | 2.40481E-03 | 4.94331E-04 |
| 11 | -94.222 | 1.70028 | -6.17632E-01 | 2.33476E-01 | -7.99361E-02 | -6.93027E-03 | 7.38851E-03 | -7.86101E-03 | -7.03423E-03 | -8.00018E-03 | -3.43171E-03 | -3.23388E-03 | -4.31819E-04 | -6.79788E-04 | -4.36081E-04 | -5.53495E-04 |
| 12 | -4.50852 | 2.10194 | -1.53474E+00 | 2.63605E-01 | -6.77921E-02 | 8.73865E-02 | 3.54359E-02 | 5.50242E-02 | 2.23610E-02 | 9.72034E-03 | -6.97351E-03 | -9.54205E-03 | -8.82919E-03 | -4.51597E-03 | -1.79561E-03 | -3.24067E-04 |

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
- The axis is still blurred by about 10 µm, so another misprint may remain.
- **Misprints corrected**: surface 8 (S9 in the patent), Q7 (order 18): 2.53617E-08 is printed,
  2.53617E-03 is used; surface 8 (S9 in the patent), Q9 (order 22): 1.79504E-08 is printed,
  1.79504E-03 is used; surface 11 (S12 in the patent), Q9 (order 22): -3.23388E-08 is printed,
  -3.23388E-03 is used; surface 12 (S13 in the patent), Q9 (order 22): -9.54205E-08 is printed,
  -9.54205E-03 is used; surface 9 (S10 in the patent), Q11 (order 26): -3.08156E-02 is printed,
  -3.08156E-03 is used. With the printed numbers the light does not focus.
- A second AI compared the numbers with the source. What it found is corrected here: the index of
  the glass 1.5441, which had been cut to 1.544, and the entrance pupil.
