# Zoom lens, 13 elements, 16.49 to 48.58 mm, f/3.63 to 5.81

- lens: US9448418B2/example-3
- source: US9448418B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.49 to 48.58
- f_number: 3.63 to 5.81
- half_field_deg: 45.4 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 6 aspheric surfaces. The focal length is 16.49 to 48.58 mm at f/3.63 to 5.81, with a
half field of 45.4 to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 16.49 | 3.63 | 45.4 | 0.7 | 14.14 | 2.2 | 2.455494 |
| 2 | 27.99 | 4.61 | 27.6 | 9.36 | 7.72 | 12.81 | 2.453962 |
| 3 | 48.58 | 5.81 | 16.2 | 21.88 | 3.49 | 24.9 | 2.439051 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.6209 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 34.9993 | 5.2 | 1.83481 / 42.73 | element 2 |
| 3 | 160.4833 | d3 | air |  |
| 4 | 44.9993 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 10.03 | 5.8 | air |  |
| 6 | -100.232 | 1.05 | 1.58313 / 59.46 | element 4, asphere |
| 7 | 21.3441 | 0.14 | air | asphere |
| 8 | 16.8926 | 2.5 | 1.94595 / 17.98 | element 5 |
| 9 | 36.4909 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 18.6899 | 2.45 | 1.80348 / 40.44 | element 6, asphere |
| 12 | -2970.5634 | 1.89 | air | asphere |
| 13 | -214748.3648 | 0.71 | 1.82 / 27.9 | element 7 |
| 14 | 15.1326 | 4.01 | 1.497 / 81.54 | element 8 |
| 15 | -12.6541 | 2.2 | air |  |
| 16 | -57.223 | 1 | 1.58313 / 59.46 | element 9, asphere |
| 17 | 37.9995 | 4.47 | air | asphere |
| 18 | 38.7071 | 2.8 | 1.70904 / 56.05 | element 10 |
| 19 | -34.3705 | 3.8 | air |  |
| 20 | -20.4469 | 0.81 | 1.71345 / 39.36 | element 11 |
| 21 | 23.37 | 3.1 | 1.6321 / 37.04 | element 12 |
| 22 | -101.5658 | d22 | air |  |
| 23 | -3297.4418 | 2.4 | 1.82001 / 46 | element 13 |
| 24 | -77.6992 | 11.83 | air |  |
| 25 | infinity | 2.85 | 1.54763 / 54.98 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -1.4765855E-04 | -4.8625792E-04 | 1.3167844E-04 | -1.4177767E-05 | 1.0353715E-07 | 5.6316752E-08 | 2.5791702E-09 |
| 7 | 0 | -5.464103E-04 | -2.3461534E-04 | 5.5223344E-05 | -1.4244118E-06 | -7.612251E-07 | 5.4180143E-09 | 8.7801675E-09 |
| 11 | 0 | 1.0852813E-05 | -7.4855809E-05 | 3.9599921E-05 | -8.9390256E-06 | -1.8348813E-06 | 9.3341107E-07 | -1.0053916E-07 |
| 12 | 0 | 1.3354157E-05 | 9.3838025E-05 | -5.4418771E-05 | 2.7739702E-05 | -5.866779E-06 | 2.6426678E-07 | -7.885386E-09 |
| 16 | 0 | -1.8475321E-04 | 2.2412869E-04 | -2.9386889E-05 | 1.8983059E-06 | 4.4876342E-07 | 1.1931679E-08 | -1.0807183E-08 |
| 17 | 0 | -2.7104807E-05 | 1.6384072E-04 | -1.481361E-05 | 7.723537E-07 | 2.3347243E-09 | 1.5866531E-08 | 4.3548581E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -1.554552E-10 | -2.7284805E-11 | -2.0597181E-12 | -1.0293307E-14 | 4.9582884E-15 | 3.0618207E-16 | 3.3012078E-17 |
| 7 | 7.1755496E-10 | -2.109498E-11 | -1.1627035E-11 | -1.3520454E-12 | -3.1622439E-14 | 1.0764336E-14 | 2.0690619E-15 |
| 11 | 2.774161E-09 | -9.9974413E-10 | -5.4893535E-12 | 2.5392007E-11 | 2.4234326E-12 | -5.2758878E-13 | -8.351113E-14 |
| 12 | 1.9662739E-08 | -3.4216618E-10 | -5.022821E-10 | -7.3437667E-11 | 7.0204465E-12 | 6.010011E-12 | -8.1353849E-13 |
| 16 | -2.5215812E-09 | -2.030039E-10 | 3.8318033E-11 | 1.7704485E-11 | 3.5823309E-12 | 3.4592999E-13 | -4.1162058E-14 |
| 17 | 5.0456663E-10 | -3.8430193E-11 | -3.2341222E-11 | -8.3678858E-12 | -1.3123551E-12 | -6.730541E-14 | 3.3626761E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.1883153E-17 | 5.0695607E-18 | 5.1472711E-19 | -7.9425527E-20 |
| 7 | 1.4287425E-16 | -1.0531626E-17 | -2.6774878E-18 | 1.0075228E-19 |
| 11 | -8.4534949E-15 | 2.774994E-15 | 1.0294153E-15 | -1.2938586E-16 |
| 12 | -1.7966048E-14 | -9.4865726E-16 | 1.4608591E-15 | -5.4064725E-17 |
| 16 | -2.7781574E-14 | -6.8630813E-15 | -6.1332048E-16 | 3.444454E-16 |
| 17 | 1.4645816E-14 | 3.1878332E-15 | 2.1003518E-16 | -1.5985069E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.49 | mm | 0.066 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 27.99 | mm | 0.112 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 48.58 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
