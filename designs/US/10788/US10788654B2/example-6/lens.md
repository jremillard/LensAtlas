# Projection zoom lens with an image inside, 23 elements, 1 to 1.7 mm, f/2 to 2.43

- lens: US10788654B2/example-6
- source: US10788654B2
- example: Example 6, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.7
- f_number: 2 to 2.43
- half_field_deg: 65.4 to 52.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The
focal length is 1 to 1.7 mm at f/2 to 2.43, with a half field of 65.4 to 52.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d18 | d22 | d29 | d31 | d39 | d41 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 65.4 | 2.72 | 5.62 | 7.64 | 0.49 | 1.51 | 1.18 | 115.9808 |
| 2 | 1.33 | 2.21 | 58.7 | 3.05 | 5.89 | 4.34 | 1.14 | 1.34 | 3.39 | 115.9808 |
| 3 | 1.7 | 2.43 | 52.4 | 3.21 | 6.51 | 1.11 | 1.53 | 1.18 | 5.61 | 115.9808 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.5914 | 0.6798 | 1.53158 / 55.08 | asphere |
| 2 | -4.4029 | 0.6308 | air | asphere |
| 3 | 6.5189 | 0.3778 | 1.5168 / 64.20 |  |
| 4 | 3.1512 | 1.3252 | air |  |
| 5 | 9.9701 | 0.2545 | 1.5168 / 64.20 |  |
| 6 | 1.9809 | 2.5214 | air |  |
| 7 | -2.1339 | 0.5196 | 1.72916 / 54.68 |  |
| 8 | -2.5283 | 0.0377 | air |  |
| 9 | 183.7333 | 2.2631 | 1.80809 / 22.76 |  |
| 10 | -4.7626 | 0.5648 | air |  |
| 11 | 8.5038 | 1.4898 | 1.43875 / 94.66 |  |
| 12 | -3.7138 | 0.2073 | 1.84666 / 23.78 |  |
| 13 | -5.2922 | 0.0377 | air |  |
| 14 | -29.9071 | 0.2074 | 1.84666 / 23.78 |  |
| 15 | 3.8526 | 1.9348 | 1.497 / 81.61 |  |
| 16 | -6.9413 | 0.0377 | air |  |
| 17 | -33.2208 | 0.6404 | 1.51007 / 56.24 | asphere |
| 18 | -10.0214 | d18 | air | asphere |
| 19 | 6.8748 | 2.0915 | 1.72916 / 54.68 |  |
| 20 | -20.9906 | 0.6712 | air |  |
| 21 | -8.6661 | 0.2262 | 1.62299 / 58.16 |  |
| 22 | -70.8494 | d22 | air |  |
| 23 | -8.4623 | 0.5657 | 1.5168 / 64.20 |  |
| 24 | 12.3123 | 0.6298 | air |  |
| 25 | 50.1231 | 1.7563 | 1.80518 / 25.42 |  |
| 26 | -8.2571 | 0.0377 | air |  |
| 27 | 7.1694 | 2.6531 | 1.8061 / 40.93 |  |
| 28 | -8.5721 | 0.3038 | 1.72825 / 28.46 |  |
| 29 | 5.7776 | d29 | air |  |
| 30 | 13.3555 | 0.708 | 1.83481 / 42.72 |  |
| 31 | -29.1233 | d31 | air |  |
| 32 | 3.9716 | 0.9266 | 1.7725 / 49.60 |  |
| 33 | -47.2607 | 0.1918 | 1.60342 / 38.03 |  |
| 34 | 2.6396 | 1.0319 | air |  |
| 35 | infinity | 1.2827 | air | stop |
| 36 | -3.0313 | 0.1996 | 1.85478 / 24.80 |  |
| 37 | -97.2714 | 0.0378 | air |  |
| 38 | 86.2112 | 0.8922 | 1.53775 / 74.70 |  |
| 39 | -3.4137 | d39 | air |  |
| 40 | 16.7632 | 1.0976 | 1.43875 / 94.66 |  |
| 41 | -6.6766 | d41 | air |  |
| 42 | 8.6932 | 0.8513 | 1.80809 / 22.76 |  |
| 43 | -372.1704 | 1.8859 | air |  |
| 44 | infinity | 4.7147 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0.0943 | air |  |
| 46 | infinity | 0.5658 | 1.48749 / 70.24 | plane plate |
| 47 | infinity | 0.0302 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.870514486 | -2.009485982429E-02 | 8.881356849107E-02 | -2.979451104551E-02 | -3.332085100953E-03 | 3.90543821272E-03 | -3.907003169112E-04 | -2.368968228919E-04 | 5.753668024369E-05 | 5.249664839984E-06 | -3.009678215361E-06 | 1.042573653408E-07 | 7.595857334399E-08 | -8.1172781339E-09 | -8.026653339325E-10 | 1.611473189123E-10 | -7.828700724988E-13 | -1.113343565774E-12 | 5.509540547227E-14 |
| 2 | -0.597511019 | -1.000152399728E-02 | 5.2796122063E-02 | -3.038662066643E-03 | -9.936772523269E-03 | 2.275900340662E-03 | 6.033803705512E-04 | -2.017825774656E-04 | -3.07882944749E-05 | 1.289839561971E-05 | 8.044835142536E-07 | -5.036554762388E-07 | -1.077180177866E-08 | 1.367989434266E-08 | -2.868732683177E-10 | -2.040495214554E-10 | 9.943347391486E-12 | 1.40949546287E-12 | -1.020868101373E-13 |
| 17 | 0 | 4.158808237247E-03 | 1.587715217535E-03 | 7.2909632047E-03 | -2.992440479795E-03 | 1.995331155634E-03 | -1.745164724874E-03 | -5.452128577965E-04 | 1.262371369235E-03 | -1.715074348217E-04 | -3.392962103692E-04 | 1.127611918081E-04 | 3.691647700319E-05 | -2.038153271646E-05 | -8.418435514567E-07 | 1.589724877385E-06 | -1.215177589821E-07 | -4.628056028654E-08 | 6.482737283984E-09 |
| 18 | 0 | 2.569311585004E-03 | 9.795437793407E-03 | -1.34790176724E-03 | 1.878180632659E-03 | 3.598194719114E-03 | -4.641349475515E-03 | 1.581495645079E-04 | 1.722561564088E-03 | -4.396637129466E-04 | -3.355408991431E-04 | 1.418289800022E-04 | 2.963012781279E-05 | -2.081200081891E-05 | -1.882392566827E-07 | 1.44927744613E-06 | -1.296575443695E-07 | -3.867895755538E-08 | 5.650504857912E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 21 |
| f_2 | focal length | position 2 | 1.33 | mm | 0.00532 | printed | Table 21 |
| f_3 | focal length | position 3 | 1.7 | mm | 0.0068 | printed | Table 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Printed with a fault: "-2-038153271646E-05" is read as -2.038153271646E-05.
- The table was read by an AI from the text of the patent and traced before it was taken.
