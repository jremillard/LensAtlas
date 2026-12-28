# Miniature camera lens with Forbes surfaces, 9 elements, 5.651 mm, f/1.51

- lens: US12306384B2/embodiment-1
- source: US12306384B2
- example: Embodiment 1, tables 1, 2
- type: miniature camera lens
- elements: 9
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.651
- f_number: 1.51
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small wide-angle lens system". It has
9 elements with 18 surfaces with Forbes Qcon polynomials up to order 30. The focal length is 5.651
mm at f/1.51, with a half field of 39 degrees.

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
- Entrance pupil diameter: 3.7423.
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9482 | 0.4116 | 1.5441 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 2.8029 | 0.0752 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 2.4239 | 0.9412 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | 21.4309 | 0.05 | air | S5 in the patent, Forbes Qcon |
| 5 | 25.2208 | 0.21 | 1.67 / 19.4 | S6 in the patent, element 3, Forbes Qcon |
| 6 | 6.2228 | 0.4644 | air | S7 in the patent, Forbes Qcon |
| 7 | 13.5534 | 0.4012 | 1.615 / 25.9 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 15.9215 | 0.05 | air | S9 in the patent, Forbes Qcon |
| 9 | -1614.2211 | 0.3573 | 1.535 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | 16.1007 | 0.1761 | air | S11 in the patent, Forbes Qcon |
| 11 | 200 | 0.3951 | 1.5441 / 56 | S12 in the patent, element 6, Forbes Qcon |
| 12 | -10.8242 | 0.207 | air | S13 in the patent, Forbes Qcon |
| 13 | 16.3115 | 0.5866 | 1.5441 / 56 | S14 in the patent, element 7, Forbes Qcon |
| 14 | -66.7083 | 0.1641 | air | S15 in the patent, Forbes Qcon |
| 15 | 3.1424 | 0.4825 | 1.5441 / 56 | S16 in the patent, element 8, Forbes Qcon |
| 16 | 5.6097 | 0.7739 | air | S17 in the patent, Forbes Qcon |
| 17 | -33.8484 | 0.5 | 1.535 / 56 | S18 in the patent, element 9, Forbes Qcon |
| 18 | 2.7148 | 0.1538 | air | S19 in the patent, Forbes Qcon |
| 19 | infinity | 0.11 | 1.5168 / 64.17 | S20 in the patent |
| 20 | infinity | 0.69 | air | S21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.66109 | 1.76418 | -1.25226E-01 | -2.04105E-02 | 2.45747E-03 | 1.08996E-03 | -1.89129E-04 | -7.55054E-05 | -9.96949E-07 | -2.91862E-06 | 4.50142E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.32122 | 1.69713 | -3.93292E-01 | 3.46853E-02 | -1.00819E-03 | -5.63281E-04 | 8.79036E-05 | 3.73121E-05 | -3.12466E-05 | 5.50599E-06 | 4.48588E-07 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.42879 | 1.68191 | -2.09946E-01 | 4.70988E-02 | -8.76925E-04 | -1.39136E-03 | 2.08640E-04 | 9.38399E-05 | -3.41796E-05 | 5.82176E-06 | 1.95532E-06 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.0132862 | 1.56708 | -6.71591E-02 | 1.26073E-02 | -4.00166E-03 | 2.50799E-03 | -8.25515E-04 | 1.39760E-04 | -1.42483E-04 | 9.68347E-05 | -1.80365E-05 | 0 | 0 | 0 | 0 | 0 |
| 5 | 79.5767 | 1.5905 | -8.52050E-04 | 1.75820E-02 | -5.90969E-03 | 3.79317E-03 | -1.52521E-03 | 2.13137E-04 | -1.37695E-04 | 1.23549E-04 | -3.65475E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | 12.9844 | 1.84972 | -3.61177E-02 | -1.77524E-02 | -5.19419E-03 | 9.00704E-03 | 7.28140E-03 | 7.17684E-03 | 2.93532E-03 | 8.16783E-04 | 1.58728E-05 | 0 | 0 | 0 | 0 | 0 |
| 7 | -0.22141 | 1.51862 | -2.41199E-01 | -8.97780E-03 | 3.77462E-03 | 1.21672E-03 | 1.31445E-04 | -2.73756E-05 | 3.61182E-05 | 1.37813E-05 | 1.58310E-05 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 2.43663 | -5.34117E-01 | 1.76944E-01 | -3.88693E-02 | -6.97206E-02 | 1.26637E-02 | 4.15384E-02 | 4.24951E-02 | 2.04656E-02 | 6.16989E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 2.02041 | 2.61819E-02 | 3.01913E-02 | -1.26119E-02 | -6.93105E-03 | 4.11213E-03 | -2.81106E-03 | 9.79931E-04 | -4.39266E-04 | 1.96397E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 2.26205 | -2.88713E-01 | 7.19280E-02 | -5.81386E-03 | 4.62101E-03 | 4.07443E-03 | -1.25575E-03 | 3.62944E-04 | -1.11150E-03 | -8.52537E-05 | 0 | 0 | 0 | 0 | 0 |
| 11 | 778.764 | 2.05702 | -7.75619E-02 | -2.51111E-02 | -4.49784E-03 | 1.81154E-03 | 5.07588E-04 | -9.19747E-04 | 2.26828E-04 | 6.51691E-05 | 3.11840E-06 | 0 | 0 | 0 | 0 | 0 |
| 12 | 7.96302 | 2.19916 | -4.51024E-02 | 2.27144E-02 | 5.10847E-03 | 2.91731E-03 | 1.33956E-03 | -1.86343E-03 | 8.73113E-05 | 1.31633E-04 | -1.61733E-05 | 0 | 0 | 0 | 0 | 0 |
| 13 | -98.942 | 2.3835 | -3.97585E-01 | -1.24190E-01 | 5.10261E-02 | -3.07155E-03 | 7.72330E-03 | -9.09902E-04 | 3.76768E-04 | -2.74745E-04 | -1.53097E-04 | 0 | 0 | 0 | 0 | 0 |
| 14 | 3.46665 | 3.32734 | -7.43636E-01 | 2.19191E-01 | 1.87827E-01 | 1.40576E-02 | 4.36386E-02 | -4.26844E-02 | -3.80403E-02 | -2.02679E-02 | -8.91476E-04 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | 3.31376 | -4.49754E+00 | 1.08249E-01 | -6.56615E-02 | -9.60269E-02 | 3.22778E-02 | 5.24156E-02 | 3.82213E-02 | 7.60173E-03 | 3.59217E-03 | -2.35265E-03 | -3.54373E-03 | 1.03492E-03 | 2.41800E-03 | 6.85905E-04 |
| 16 | 0 | 3.71451 | -2.58451E+00 | 4.61963E-01 | -4.22960E-03 | -5.73037E-02 | -1.43935E-02 | 1.36175E-03 | 8.65205E-03 | -9.58093E-03 | 1.20402E-03 | -2.54277E-04 | -2.85674E-03 | -1.77253E-03 | -2.43927E-03 | -1.43555E-03 |
| 17 | 60.9069 | 4.38759 | -1.26358E+00 | 1.09862E+00 | -5.85043E-01 | 2.45261E-01 | -8.71405E-02 | 2.56056E-02 | -2.19685E-02 | -2.58430E-03 | -2.08263E-03 | -1.15719E-02 | -6.05821E-03 | -1.17453E-03 | -4.30567E-03 | -1.62027E-03 |
| 18 | -11.8647 | 4.93685 | -3.26418E+00 | 4.71388E-01 | -3.32101E-01 | 2.74955E-02 | -3.99301E-02 | 8.39875E-02 | 3.69170E-02 | 2.51366E-02 | -2.48569E-03 | -1.04734E-02 | -1.53462E-02 | -1.74611E-02 | -1.12865E-02 | -3.10180E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: paraxial focus from the last surface, compared with the printed distance to the image |  | 0.69 | mm | 0.02 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 39 deg | 4.737 | mm | 0.0947 | printed | tables and text next to them |

## Printed but not compared

- The patent does not print the focal length. The value in the header, 5.651 mm, is calculated.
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
