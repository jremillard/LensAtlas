# Miniature camera lens with Forbes surfaces, 9 elements, 5.581 mm, f/1.52

- lens: US12306384B2/embodiment-3
- source: US12306384B2
- example: Embodiment 3, tables 5, 6
- type: miniature camera lens
- elements: 9
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.581
- f_number: 1.52
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by SEKONIX CO., LTD., from the patent "Small wide-angle lens system". It has
9 elements with 18 surfaces with Forbes Qcon polynomials up to order 20. The focal length is 5.581
mm at f/1.52, with a half field of 41.8 degrees.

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
- Entrance pupil diameter: 3.6715.
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9836 | 0.4836 | 1.5441 / 56 | S2 in the patent, element 1, Forbes Qcon |
| 2 | 2.8623 | 0.1 | air | S3 in the patent, stop, Forbes Qcon |
| 3 | 2.485 | 0.8945 | 1.5441 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 4 | 19.8221 | 0.1 | air | S5 in the patent, Forbes Qcon |
| 5 | 22.3149 | 0.35 | 1.67 / 19.4 | S6 in the patent, element 3, Forbes Qcon |
| 6 | 6.4455 | 0.3223 | air | S7 in the patent, Forbes Qcon |
| 7 | 6.4663 | 0.35 | 1.615 / 25.9 | S8 in the patent, element 4, Forbes Qcon |
| 8 | 6.4552 | 0.1 | air | S9 in the patent, Forbes Qcon |
| 9 | 96.8303 | 0.5794 | 1.535 / 56 | S10 in the patent, element 5, Forbes Qcon |
| 10 | -62.8187 | 0.1733 | air | S11 in the patent, Forbes Qcon |
| 11 | -11.3843 | 0.3918 | 1.615 / 25.9 | S12 in the patent, element 6, Forbes Qcon |
| 12 | -10.5509 | 0.102 | air | S13 in the patent, Forbes Qcon |
| 13 | 20.2131 | 0.6116 | 1.615 / 23.9 | S14 in the patent, element 7, Forbes Qcon |
| 14 | -25.518 | 0.1328 | air | S15 in the patent, Forbes Qcon |
| 15 | 3.1701 | 0.4458 | 1.5441 / 56 | S16 in the patent, element 8, Forbes Qcon |
| 16 | 5.5326 | 0.7883 | air | S17 in the patent, Forbes Qcon |
| 17 | -35.5298 | 0.35 | 1.535 / 56 | S18 in the patent, element 9, Forbes Qcon |
| 18 | 2.7596 | 0.1457 | air | S19 in the patent, Forbes Qcon |
| 19 | infinity | 0.11 | 1.5168 / 64.17 | S20 in the patent |
| 20 | infinity | 0.6862 | air | S21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.2002 | 1.76418 | -1.40066E-01 | -2.58259E-02 | 1.30575E-03 | 7.78247E-04 | -1.27344E-04 | -4.51953E-05 | 6.48131E-06 | -6.44615E-06 | 4.50142E-06 |
| 2 | -1.69077 | 1.69713 | -4.07702E-01 | 2.94690E-02 | -2.13144E-03 | -4.50473E-04 | 5.24185E-05 | 5.07875E-05 | -2.10922E-05 | 4.12365E-06 | -2.61667E-07 |
| 3 | -0.434135 | 1.68191 | -2.10787E-01 | 4.78574E-02 | -1.31584E-03 | -1.17503E-03 | 1.72612E-04 | 7.91821E-05 | -1.38715E-05 | 4.17175E-06 | 2.12357E-07 |
| 4 | -8.94271 | 1.56708 | -5.56097E-02 | 1.72957E-02 | -4.75623E-03 | 2.30779E-03 | -7.94983E-04 | 1.56532E-04 | -1.50545E-04 | 1.05392E-04 | -2.02919E-05 |
| 5 | 81.7534 | 1.5905 | -5.33183E-03 | 1.37518E-02 | -5.83144E-03 | 3.40883E-03 | -1.34464E-03 | 1.94762E-04 | -1.05373E-04 | 1.14502E-04 | -3.67166E-05 |
| 6 | 13.3582 | 1.84972 | -2.91489E-02 | -1.86480E-02 | -5.64053E-03 | 8.05860E-03 | 7.19086E-03 | 8.16559E-03 | 4.19842E-03 | 1.48012E-03 | 2.64994E-04 |
| 7 | 0 | 1.46332 | -1.93458E-01 | -4.36617E-03 | -1.91869E-04 | 6.36215E-04 | 1.89378E-04 | -6.94621E-06 | 6.38452E-06 | -1.06002E-05 | 4.82068E-06 |
| 8 | 0 | 2.43663 | -5.94917E-01 | 1.85318E-01 | -2.49457E-02 | -7.46035E-02 | 5.51299E-03 | 5.04747E-02 | 4.13026E-02 | 1.84565E-02 | 4.63270E-03 |
| 9 | 0 | 2.02041 | 4.32880E-02 | 9.41742E-03 | -6.45496E-03 | -2.70176E-03 | -5.44654E-04 | -7.48185E-04 | 1.52873E-04 | -1.94456E-04 | 2.37579E-04 |
| 10 | 0 | 2.26205 | -2.13245E-01 | 7.87719E-02 | -4.72525E-03 | -3.32068E-03 | 6.45686E-03 | -6.83021E-04 | 2.34981E-03 | 1.78532E-03 | 1.35512E-03 |
| 11 | 1.53188 | 2.11002 | -7.01300E-02 | -2.43869E-02 | -6.60449E-03 | -8.76002E-04 | 2.04648E-03 | -1.28604E-04 | 5.51142E-06 | -3.21609E-04 | -7.35047E-06 |
| 12 | 1.59549 | 2.32261 | -5.50881E-03 | 9.97043E-03 | 6.54691E-03 | 2.17735E-03 | 2.89643E-04 | -6.26234E-04 | 3.94714E-05 | -1.24782E-04 | -8.59124E-05 |
| 13 | -98.942 | 2.3835 | -3.47582E-01 | -1.19960E-01 | 4.88946E-02 | -1.10203E-03 | 6.30894E-03 | -1.69001E-03 | 4.96279E-04 | -1.33737E-04 | -6.24237E-05 |
| 14 | 3.46665 | 3.32734 | -5.01755E-01 | 2.59726E-01 | 1.74541E-01 | 6.88857E-03 | 4.79780E-02 | -3.63332E-02 | -4.09629E-02 | -2.57379E-02 | -2.76945E-03 |
| 15 | 0 | 3.28326 | -4.29237E+00 | 1.86163E-01 | -1.07428E-01 | -1.20887E-01 | 5.00308E-02 | 6.27950E-02 | 2.44838E-02 | 4.31140E-03 | 1.76298E-03 |
| 16 | 0 | 3.71451 | -2.71225E+00 | 4.74739E-01 | -8.96652E-03 | -6.72728E-02 | -8.41482E-03 | 1.33492E-02 | -1.04904E-03 | 1.91973E-03 | -2.29518E-04 |
| 17 | 66.7072 | 4.38759 | -1.34929E+00 | 1.11767E+00 | -5.70054E-01 | 2.51983E-01 | -9.48417E-02 | 3.85267E-02 | -3.15680E-02 | 1.53627E-02 | -7.06468E-03 |
| 18 | -14.0615 | 4.93685 | -2.89582E+00 | 4.89376E-01 | -2.48197E-01 | 1.22136E-01 | -1.63742E-02 | 5.92117E-02 | -3.75324E-03 | 7.42454E-03 | -1.17304E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: paraxial focus from the last surface, compared with the printed distance to the image |  | 0.6862 | mm | 0.02 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 41.8 deg | 5.268 | mm | 0.105 | printed | tables and text next to them |

## Printed but not compared

- The patent does not print the focal length. The value in the header, 5.581 mm, is calculated.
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
