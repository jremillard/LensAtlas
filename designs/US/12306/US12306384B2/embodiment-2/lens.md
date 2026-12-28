# Miniature camera lens with Forbes surfaces, 9 elements, 5.728 mm, f/1.52

- lens: US12306384B2/embodiment-2
- source: US12306384B2
- example: Embodiment 2, tables 3, 4
- type: miniature camera lens
- elements: 9
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.728
- f_number: 1.52
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small wide-angle lens system". It has
9 elements with 18 surfaces with Forbes Qcon polynomials up to order 20. The focal length is 5.728
mm at f/1.52, with a half field of 40.6 degrees.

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
- Entrance pupil diameter: 3.7686.
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0058 | 0.5138 | 1.5441 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 2.8242 | 0.1 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 2.4604 | 0.8861 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | 24.8408 | 0.0507 | air | S5 in the patent, Forbes Qcon |
| 5 | 27.8491 | 0.35 | 1.67 / 19.4 | S6 in the patent, element 3, Forbes Qcon |
| 6 | 6.425 | 0.4144 | air | S7 in the patent, Forbes Qcon |
| 7 | 8.0569 | 0.3941 | 1.615 / 25.9 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 12.2253 | 0.1329 | air | S9 in the patent, Forbes Qcon |
| 9 | -8.8949 | 0.35 | 1.535 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | -10.0689 | 0.3348 | air | S11 in the patent, Forbes Qcon |
| 11 | -6.1939 | 0.2 | 1.615 / 25.9 | S12 in the patent, element 6, Forbes Qcon |
| 12 | -7.1999 | 0.0741 | air | S13 in the patent, Forbes Qcon |
| 13 | 97.5811 | 0.7479 | 1.5441 / 56 | S14 in the patent, element 7, Forbes Qcon |
| 14 | -8.8419 | 0.1015 | air | S15 in the patent, Forbes Qcon |
| 15 | 3.1535 | 0.5299 | 1.5441 / 56 | S16 in the patent, element 8, Forbes Qcon |
| 16 | 5.4664 | 0.7278 | air | S17 in the patent, Forbes Qcon |
| 17 | -34.7066 | 0.3919 | 1.535 / 56 | S18 in the patent, element 9, Forbes Qcon |
| 18 | 2.8667 | 0.1912 | air | S19 in the patent, Forbes Qcon |
| 19 | infinity | 0.11 | 1.5168 / 64.17 | S20 in the patent |
| 20 | infinity | 0.7442 | air | S21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.97251 | 1.76418 | -1.32357E-01 | -2.25657E-02 | 4.86434E-04 | 4.91752E-04 | -7.98172E-05 | -4.68166E-05 | 1.67550E-05 | -1.13924E-05 | 4.50142E-06 |
| 2 | -1.62301 | 1.69713 | -4.04855E-01 | 3.08801E-02 | -2.53850E-03 | -7.90224E-04 | 1.77213E-04 | 2.62786E-05 | -2.25383E-05 | 8.78007E-06 | -1.44863E-06 |
| 3 | -0.434275 | 1.68191 | -2.10212E-01 | 4.67699E-02 | -9.84563E-04 | -1.50456E-03 | 2.66513E-04 | 4.42069E-05 | -2.61184E-05 | 6.93073E-06 | 8.80594E-07 |
| 4 | -0.013438 | 1.56708 | -5.14992E-02 | 1.77913E-02 | -4.42629E-03 | 2.41487E-03 | -9.01190E-04 | 1.30802E-04 | -1.66018E-04 | 1.19205E-04 | -2.22467E-05 |
| 5 | 6.15687 | 1.5905 | -1.90449E-03 | 1.64365E-02 | -5.76589E-03 | 3.61358E-03 | -1.47100E-03 | 2.14375E-04 | -1.62222E-04 | 1.59719E-04 | -4.18710E-05 |
| 6 | 13.5612 | 1.84972 | -2.92372E-02 | -1.70328E-02 | -6.88616E-03 | 8.00391E-03 | 8.20402E-03 | 8.49877E-03 | 4.18331E-03 | 1.40932E-03 | 1.87688E-04 |
| 7 | 0 | 1.46332 | -1.91716E-01 | -3.55382E-03 | 4.18327E-04 | 4.75838E-04 | 2.09985E-04 | -3.16708E-05 | 1.06645E-05 | -1.30155E-05 | 5.05742E-06 |
| 8 | 0 | 2.43663 | -4.97573E-01 | 1.85590E-01 | -4.14229E-02 | -7.07545E-02 | 8.74676E-03 | 4.74454E-02 | 4.23475E-02 | 1.93236E-02 | 4.66943E-03 |
| 9 | 0 | 2.02041 | 5.45726E-02 | 9.78007E-03 | -6.39193E-03 | -5.63272E-03 | 2.58308E-03 | -1.66297E-03 | -5.18602E-05 | -1.16741E-04 | 2.99951E-04 |
| 10 | 0 | 2.26205 | -1.83830E-01 | 5.87053E-02 | 2.65481E-03 | -2.74726E-03 | 4.77565E-03 | -1.08380E-03 | 2.27380E-03 | 1.35365E-03 | 8.16804E-04 |
| 11 | -0.157432 | 2.03137 | -1.39378E-03 | -1.62915E-03 | -5.02539E-04 | -8.95346E-05 | -9.78873E-06 | -5.79898E-07 | 0 | 0 | 0 |
| 12 | 0.30102 | 2.13499 | 1.17287E-04 | 1.53203E-03 | 4.51827E-04 | 7.00860E-05 | 6.49516E-06 | 3.85526E-07 | 0 | 0 | 0 |
| 13 | -98.942 | 2.3835 | -3.70778E-01 | -1.18236E-01 | 4.15023E-02 | -4.08647E-03 | 6.13487E-03 | -3.30158E-04 | 6.77678E-04 | -3.90806E-04 | -6.32867E-05 |
| 14 | 3.46665 | 3.32734 | -4.56365E-01 | 2.46090E-01 | 1.12293E-01 | 3.23184E-02 | 5.78399E-02 | -4.33432E-02 | -5.01708E-02 | -2.11844E-02 | -4.66587E-04 |
| 15 | 0 | 3.28326 | -4.25906E+00 | 1.79177E-01 | -1.27324E-01 | -9.47254E-02 | 3.32768E-02 | 6.33166E-02 | 2.28084E-02 | 3.40142E-03 | 1.57492E-03 |
| 16 | 0 | 3.71451 | -2.73524E+00 | 6.17853E-01 | -5.86388E-02 | -6.62766E-02 | -2.18631E-02 | 2.04627E-02 | -6.29581E-03 | -1.02891E-03 | 5.30409E-04 |
| 17 | 66.1746 | 4.38759 | -1.37634E+00 | 1.15475E+00 | -5.65778E-01 | 2.38186E-01 | -9.29904E-02 | 3.82411E-02 | -1.89211E-02 | 1.01546E-02 | -7.39024E-03 |
| 18 | -15.8904 | 4.93685 | -2.21719E+00 | 4.50493E-01 | -1.07718E-01 | 1.66205E-01 | 1.21785E-02 | 4.10216E-02 | -1.14713E-02 | -7.20690E-04 | -8.88470E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: paraxial focus from the last surface, compared with the printed distance to the image |  | 0.7442 | mm | 0.02 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 40.6 deg | 5.247 | mm | 0.105 | printed | tables and text next to them |

## Printed but not compared

- The patent does not print the focal length. The value in the header, 5.728 mm, is calculated.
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
