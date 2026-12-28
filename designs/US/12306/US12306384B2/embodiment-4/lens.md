# Miniature camera lens with Forbes surfaces, 9 elements, 5.631 mm, f/1.51

- lens: US12306384B2/embodiment-4
- source: US12306384B2
- example: Embodiment 4, tables 7, 8
- type: miniature camera lens
- elements: 9
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.631
- f_number: 1.51
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small wide-angle lens system". It has
9 elements with 18 surfaces with Forbes Qcon polynomials up to order 30. The focal length is 5.631
mm at f/1.51, with a half field of 39.8 degrees.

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
- Entrance pupil diameter: 3.7289.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0536 | 0.4448 | 1.5441 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 3.0142 | 0.1029 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 2.6355 | 0.9642 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | -54.5712 | 0.1 | air | S5 in the patent, Forbes Qcon |
| 5 | -36.5511 | 0.3609 | 1.67 / 19.4 | S6 in the patent, element 3, Forbes Qcon |
| 6 | 6.876 | 0.3261 | air | S7 in the patent, Forbes Qcon |
| 7 | 11.5111 | 0.4293 | 1.615 / 25.9 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 26.668 | 0.1 | air | S9 in the patent, Forbes Qcon |
| 9 | -112.0658 | 0.4137 | 1.535 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | 275.5777 | 0.2505 | air | S11 in the patent, Forbes Qcon |
| 11 | -10.8101 | 0.4283 | 1.5441 / 56 | S12 in the patent, element 6, Forbes Qcon |
| 12 | -9.2919 | 0.1021 | air | S13 in the patent, Forbes Qcon |
| 13 | 8.967 | 0.5368 | 1.5441 / 56 | S14 in the patent, element 7, Forbes Qcon |
| 14 | 45.6405 | 0.1001 | air | S15 in the patent, Forbes Qcon |
| 15 | 3.2819 | 0.5448 | 1.5441 / 56 | S16 in the patent, element 8, Forbes Qcon |
| 16 | 4.754 | 0.8419 | air | S17 in the patent, Forbes Qcon |
| 17 | -33.145 | 0.5248 | 1.535 / 56 | S18 in the patent, element 9, Forbes Qcon |
| 18 | 3.0271 | 0.1725 | air | S19 in the patent, Forbes Qcon |
| 19 | infinity | 0.11 | 1.5168 / 64.17 | S20 in the patent |
| 20 | infinity | 0.51 | air | S21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.45702 | 1.76418 | -1.46241E-01 | -2.78718E-02 | 9.15796E-04 | 9.61559E-04 | -1.36936E-04 | -5.00362E-05 | -3.56029E-06 | -7.46337E-06 | 4.50142E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.48585 | 1.69713 | -4.01795E-01 | 2.85583E-02 | -2.44299E-03 | -3.40691E-04 | 2.22339E-05 | 4.42490E-05 | -2.24466E-05 | 3.66857E-06 | -5.00583E-08 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.398152 | 1.68191 | -2.07599E-01 | 4.92260E-02 | -8.54544E-04 | -1.05142E-03 | 2.07564E-04 | 6.84128E-05 | -1.21855E-05 | 7.54999E-06 | -1.15916E-06 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.0132848 | 1.56708 | -5.77575E-02 | 1.70508E-02 | -3.23671E-03 | 1.77035E-03 | -4.54879E-04 | 1.20468E-04 | -1.21698E-04 | 7.90223E-05 | -1.54272E-05 | 0 | 0 | 0 | 0 | 0 |
| 5 | 79.5767 | 1.5905 | 6.88909E-03 | 1.07505E-02 | -5.06839E-03 | 3.00756E-03 | -1.06360E-03 | 2.04460E-04 | -9.82455E-05 | 8.76028E-05 | -3.07369E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | 14.1356 | 1.84972 | -3.40113E-02 | -1.77774E-02 | -2.76671E-03 | 9.00401E-03 | 5.98022E-03 | 6.51753E-03 | 2.97556E-03 | 9.76386E-04 | 9.70022E-05 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 1.46332 | -1.91833E-01 | -1.72584E-03 | -8.80444E-05 | 9.57890E-04 | 5.00829E-05 | -2.68530E-05 | -7.37560E-06 | -1.08752E-05 | 3.13232E-06 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 2.43663 | -4.98109E-01 | 1.75449E-01 | -4.83241E-02 | -6.34049E-02 | 9.53419E-03 | 4.30838E-02 | 4.05487E-02 | 2.32526E-02 | 6.40326E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 2.02041 | 2.72003E-02 | 2.66273E-02 | -1.01997E-02 | -5.49216E-03 | 5.47078E-04 | 6.37007E-04 | 2.70069E-04 | -1.93336E-04 | 3.67581E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 2.26205 | -2.75359E-01 | 7.93428E-02 | -1.20289E-02 | 5.27778E-04 | 6.07248E-03 | 7.41324E-04 | 6.17910E-04 | -3.60050E-04 | 1.46114E-04 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0.607808 | 2.10458 | -5.03831E-02 | -1.16906E-02 | 4.47425E-03 | 1.05333E-03 | 1.95481E-03 | -1.80630E-04 | 8.71164E-05 | -6.64238E-05 | -6.61963E-05 | 0 | 0 | 0 | 0 | 0 |
| 12 | 3.44279 | 2.24911 | -1.84515E-02 | 1.73720E-02 | 6.74041E-03 | 5.12153E-03 | 1.81228E-03 | -9.00150E-04 | 1.08905E-04 | -1.51573E-04 | -9.50389E-06 | 0 | 0 | 0 | 0 | 0 |
| 13 | -98.942 | 2.3835 | -3.53296E-01 | -1.14708E-01 | 4.71675E-02 | -5.77507E-04 | 7.59638E-03 | -1.30171E-03 | 3.86700E-04 | -3.94671E-04 | -3.58865E-05 | 0 | 0 | 0 | 0 | 0 |
| 14 | 3.46665 | 3.32734 | -6.88451E-01 | 2.62754E-01 | 1.99929E-01 | -1.43578E-02 | 6.00338E-02 | -3.59511E-02 | -4.40201E-02 | -2.84187E-02 | -3.17998E-03 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | 3.30516 | -4.09574E+00 | -6.52682E-02 | -1.09991E-01 | -6.98075E-02 | 5.15918E-02 | 5.45973E-02 | 2.38449E-02 | 3.98055E-03 | 5.20799E-03 | 2.34553E-03 | -8.97024E-04 | 9.56483E-05 | 7.98649E-04 | 1.83246E-04 |
| 16 | 0 | 3.71451 | -2.77351E+00 | 4.19220E-01 | -7.58251E-02 | -1.96181E-02 | -9.80210E-03 | 1.02952E-02 | -6.64263E-04 | -4.95735E-03 | -4.26512E-04 | 2.21256E-03 | -1.07302E-03 | -5.69068E-04 | -1.24127E-03 | -7.15067E-04 |
| 17 | 68.6898 | 4.38759 | -1.17129E+00 | 1.09415E+00 | -5.68761E-01 | 2.39553E-01 | -8.18216E-02 | 3.42412E-03 | -2.23537E-02 | -3.54784E-03 | -2.17337E-03 | -4.94243E-03 | -5.33786E-03 | -1.49099E-03 | -4.99158E-03 | -2.15873E-03 |
| 18 | -9.98832 | 4.93685 | -2.74293E+00 | 3.07544E-01 | -3.22921E-01 | 7.46240E-02 | -3.14535E-02 | 7.09994E-02 | 3.81175E-02 | 3.39913E-02 | 1.36729E-04 | -1.08600E-02 | -1.33549E-02 | -6.60100E-03 | -2.94054E-03 | 1.73198E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: paraxial focus from the last surface, compared with the printed distance to the image |  | 0.51 | mm | 0.02 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 39.8 deg | 4.975 | mm | 0.0995 | printed | tables and text next to them |

## Printed but not compared

- The patent does not print the focal length. The value in the header, 5.631 mm, is calculated.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read by an AI: radii, distances and glasses from the patent's text, the
  coefficients from the images of FIG. 13A to 17B, because the patent has these tables only as
  pictures. The radii of both agree. An independent ray tracer then tested the lens: with every
  table the axis is sharp within 1 µm up to f/1.51.
- The entrance pupil diameter is the calculated focal length divided by the printed F-number. The
  rim of the stop in the table is slightly larger.
- The image height is calculated from the printed ratio TL/ImagH and the total length of the table.
- A second AI compared the numbers with the source. What it found is corrected here: the index of
  the glass 1.5441, which had been cut to 1.544.
