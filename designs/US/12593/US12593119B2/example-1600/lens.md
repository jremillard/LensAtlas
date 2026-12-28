# Miniature camera lens with aspheric surfaces, 6 elements, 9.37 mm, f/1.84

- lens: US12593119B2/example-1600
- source: US12593119B2
- example: Example 1600, tables 38, 39
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.37
- f_number: 1.84
- half_field_deg: 40
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics Ltd., from the patent "Slim pop-out wide camera lenses". It
has 6 elements with 12 even aspheres. The focal length is 9.37 mm at f/1.84, with a half field of 40
degrees. It is a phone camera that pops out: when it is off, the space before the last lens group or
the image collapses. The table here is the working state.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Indices and Abbe numbers are printed with two decimals. The patent says that its focal lengths are
  for 555 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 5.0924.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.122 | air | S1 in the patent, stop |
| 2 | 3.227 | 1.443 | 1.53 / 55.69 | S2 in the patent, element 1, asphere |
| 3 | 18.976 | 0.017 | air | S3 in the patent, asphere |
| 4 | 3.461 | 0.284 | 1.66 / 20.37 | S4 in the patent, element 2, asphere |
| 5 | 2.252 | 1.075 | air | S5 in the patent, asphere |
| 6 | 13.144 | 0.808 | 1.57 / 37.43 | S6 in the patent, element 3, asphere |
| 7 | 52.54 | 0.551 | air | S7 in the patent, asphere |
| 8 | 5.277 | 0.361 | 1.59 / 28.3 | S8 in the patent, element 4, asphere |
| 9 | 6.014 | 0.934 | air | S9 in the patent, asphere |
| 10 | -53.694 | 0.604 | 1.54 / 55.93 | S10 in the patent, element 5, asphere |
| 11 | -3.798 | 0.499 | air | S11 in the patent, asphere |
| 12 | -8.2 | 0.499 | 1.53 / 55.69 | S12 in the patent, element 6, asphere |
| 13 | 4.791 | 2.333 | air | S13 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.17 | S14 in the patent |
| 15 | infinity | 0.39 | air | S15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.222E-04 | -4.323E-04 | 9.425E-05 | -2.325E-05 | 3.135E-06 | -3.321E-07 | 1.739E-08 |
| 3 | 0 | -1.488E-03 | 2.408E-03 | -1.278E-03 | 3.596E-04 | -5.754E-05 | 4.985E-06 | -1.807E-07 |
| 4 | 0 | -3.295E-02 | 1.182E-02 | -3.724E-03 | 8.317E-04 | -1.178E-04 | 9.389E-06 | -3.464E-07 |
| 5 | 0 | -3.670E-02 | 1.014E-02 | -2.509E-03 | 2.460E-04 | 2.627E-05 | -9.329E-06 | 2.372E-07 |
| 6 | 0 | -4.156E-03 | 1.429E-04 | 2.540E-04 | -3.190E-04 | 1.243E-04 | -2.388E-05 | 1.773E-06 |
| 7 | 0 | -1.490E-02 | 2.801E-03 | -1.612E-03 | 4.400E-04 | -8.468E-05 | 9.509E-06 | -5.306E-07 |
| 8 | 0 | -2.351E-02 | 2.210E-03 | -4.348E-04 | 8.410E-05 | -2.403E-05 | 3.251E-06 | -1.327E-07 |
| 9 | 0 | -1.965E-02 | 6.792E-04 | 3.093E-04 | -1.002E-04 | 1.824E-05 | -1.666E-06 | 5.839E-08 |
| 10 | 0 | 6.912E-03 | -1.457E-03 | -7.604E-04 | 1.604E-04 | -3.126E-06 | -1.293E-06 | 7.684E-08 |
| 11 | 0 | 3.911E-02 | -7.011E-03 | 4.579E-04 | 4.776E-05 | -9.884E-06 | 5.758E-07 | -1.089E-08 |
| 12 | 0 | 3.459E-04 | -5.140E-03 | 1.727E-03 | -2.634E-04 | 2.080E-05 | -8.200E-07 | 1.276E-08 |
| 13 | 0 | -3.175E-02 | 4.512E-03 | -5.677E-04 | 5.143E-05 | -3.272E-06 | 1.216E-07 | -1.885E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.37 | mm | 0.0375 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 7.02 | mm | 0.0562 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -10.67 | mm | 0.0854 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 30.59 | mm | 0.245 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 61.61 | mm | 0.493 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 7.45 | mm | 0.0596 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -5.56 | mm | 0.0445 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 40 deg | 8 | mm | 0.16 | printed | tables and text next to them |

## Printed but not compared

- Total length 10.01 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 10.008.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The focal length is up to 4.6% off, because the indices are printed with only two decimals. The
  axis is sharp if the image plane is moved to the best focus, by up to 0.33 mm.
- The space that collapses when the camera is off is that of the working state.
- **Doubtful value** `f_element2` (calculated -10.77): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.555 µm, estimated from the Abbe numbers, all of these agree.
- **Doubtful value** `f`: printed 9.37, calculated 9.496. The indices are printed with two decimals,
  which is enough to explain it.
- **Doubtful value** `f_element1`: printed 7.02, calculated 7.111. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element5`: printed 7.45, calculated 7.537. The indices are printed with two
  decimals, which is enough to explain it.
- **Doubtful value** `f_element6`: printed -5.56, calculated -5.631. The indices are printed with
  two decimals, which is enough to explain it.
- **Doubtful value** `ih`: printed 8, calculated 7.609. No misprint was found that explains it.
- A second AI compared the numbers with the source. What it found is corrected here: notes.
