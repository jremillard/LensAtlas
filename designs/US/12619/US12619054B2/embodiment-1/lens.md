# Telephoto lens with aspheric surfaces, 5 elements, 18.099 mm, f/2.79

- lens: US12619054B2/embodiment-1
- source: US12619054B2
- example: Embodiment 1, tables 1, 2
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.099
- f_number: 2.79
- half_field_deg: 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by SEKONIX CO., LTD., from the patent "Small lens system". It has 5 elements with
10 even aspheres. The focal length is 18.099 mm at f/2.79, with a half field of 10.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: 6.487.
- Half field: 10.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 336.6808 | 0.445 | 1.535 / 56 | S2 in the patent, element 1, asphere |
| 2 | 120.827 | 0.05 | air | S3 in the patent, asphere |
| 3 | 3.6593 | 2.7391 | 1.535 / 56 | S4 in the patent, element 2, asphere |
| 4 | 707.8568 | 0.54 | air | S5 in the patent, asphere |
| 5 | -68.6152 | 0.6243 | 1.634 / 23.9 | S6 in the patent, element 3, stop, asphere |
| 6 | 4.1505 | 2.7614 | air | S7 in the patent, asphere |
| 7 | 44.0441 | 0.5 | 1.567 / 38 | S8 in the patent, element 4, asphere |
| 8 | 13.0481 | 0.3174 | air | S9 in the patent, asphere |
| 9 | 15.5931 | 0.5455 | 1.661 / 20.4 | S10 in the patent, element 5, asphere |
| 10 | -42.8125 | 6 | air | S11 in the patent, asphere |
| 11 | infinity | 0.11 | 1.5231 / 55 | S12 in the patent |
| 12 | infinity | 2.1812 | air | S13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 2.20510E-03 | -7.96835E-04 | 2.60586E-04 | -4.83515E-05 | 5.22160E-06 | -3.34734E-07 | 1.13562E-08 |
| 2 | 99 | -8.23429E-04 | 1.74659E-04 | 7.77280E-05 | -2.84319E-05 | 4.10630E-06 | -3.30168E-07 | 1.38984E-08 |
| 3 | -0.514326 | -1.94150E-03 | 9.59243E-04 | -1.49559E-04 | 1.32513E-05 | -1.31616E-07 | -6.64425E-08 | 5.28428E-09 |
| 4 | 99 | 1.63444E-03 | 1.62629E-04 | -3.79072E-05 | 5.11571E-06 | 2.62743E-06 | -5.13617E-07 | 2.37390E-08 |
| 5 | 99 | 8.19553E-04 | 6.37131E-04 | -2.48784E-04 | 2.80700E-05 | 1.94727E-05 | -7.18439E-06 | 9.08049E-07 |
| 6 | 0.638173 | 1.67548E-03 | 4.20520E-04 | 5.69582E-04 | -5.53044E-04 | 2.88425E-04 | -7.72370E-05 | 1.03484E-05 |
| 7 | 12.4296 | -8.72991E-04 | -3.45826E-03 | 3.10747E-03 | -1.49434E-03 | 4.62873E-04 | -8.66113E-05 | 8.65080E-06 |
| 8 | 11.7354 | 3.26746E-03 | -9.29923E-03 | 6.12416E-03 | -2.48627E-03 | 6.78162E-04 | -1.15671E-04 | 1.09186E-05 |
| 9 | 15.1656 | 2.23324E-03 | -6.69040E-03 | 2.38113E-03 | -2.65765E-04 | -1.94569E-04 | 1.13962E-04 | -2.91164E-05 |
| 10 | -99 | -1.01980E-03 | -2.43601E-03 | 6.75628E-04 | -2.05563E-04 | 8.99040E-05 | -3.79189E-05 | 9.68675E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.50087E-10 | 0 |
| 2 | -2.33582E-10 | 0 |
| 3 | -1.21721E-10 | 0 |
| 4 | -1.68824E-10 | 0 |
| 5 | -4.17128E-08 | 0 |
| 6 | -5.52652E-07 | 0 |
| 7 | -3.49993E-07 | 0 |
| 8 | -4.69665E-07 | 0 |
| 9 | 3.85114E-06 | -2.23841E-07 |
| 10 | -1.30802E-06 | 7.01228E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: paraxial focus from the last surface, compared with the printed distance to the image |  | 2.1812 | mm | 0.02 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 10.9 deg | 3.528 | mm | 0.0706 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The table calls the coefficients Qcon and prints no normalization radius. Read as Forbes terms
  they blur the axis by more than 0.4 mm; read as plain even powers of r the light of embodiments 1
  and 3 comes together within 1 µm. So they are A4 to A20 here.
- The filter is only named, D263T. Its index 1.5231 and Abbe number 55 are not from the patent.
- A second AI compared the numbers with the source and found no mistake.
