# Miniature camera lens, 6 elements, f/2

- lens: US11073680B2/embodiment-1
- source: US11073680B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.319
- f_number: 2
- half_field_deg: 41.595
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of −++−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
patent prints no focal length; the table gives 3.348 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.062 behind surface 2, as printed in the patent.
- Entrance pupil diameter 1.674.
- Half field: 41.595 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.181 | 0.215 | 1.5352 / 56.09 | element 1, asphere |
| 2 | 2.412 | 0.092 | air | asphere |
| 3 | 1.379 | 0.215 | 1.6613 / 20.37 | element 2, asphere |
| 4 | 1.305 | 0.035 | air | asphere |
| 5 | 1.393 | 0.53 | 1.5352 / 56.09 | element 3, asphere |
| 6 | -10.76 | 0.595 | air | asphere |
| 7 | -1.985 | 0.257 | 1.6613 / 20.37 | element 4, asphere |
| 8 | -3.976 | 0.23 | air | asphere |
| 9 | -4.047 | 0.452 | 1.5352 / 56.09 | element 5, asphere |
| 10 | -0.908 | 0.049 | air | asphere |
| 11 | 1.247 | 0.35 | 1.7015 / 41.24 | element 6, asphere |
| 12 | 0.659 | 1.38 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -55.503 | -1.47E-01 | 2.1937E-01 | -3.7646E-01 | 3.1324E-01 | 4.8749E-02 | -2.604E-01 | 1.0601E-01 |
| 2 | -27.532 | -3.3797E-01 | 2.125E-01 | -1.4635E-02 | 5.6901E-02 | -3.2605E-01 | 2.98E-01 | -8.8697E-02 |
| 3 | -6.1613 | -2.2036E-01 | -2.7491E-01 | 3.6987E-01 | 8.0348E-02 | -2.2225E-01 | -4.8561E-01 | 5.0454E-01 |
| 4 | -2.4321 | -2.6133E-01 | -2.4029E-01 | 3.6076E-01 | -5.3565E-02 | -2.0523E-01 | -1.3254E-02 | 1.3212E-01 |
| 5 | 0.5023 | -2.442E-01 | 1.0023E-01 | -4.3782E-02 | 2.0302E-02 | -2.0017E-01 | 2.3962E-01 | -9.9321E-02 |
| 6 | 99.395 | -1.9755E-02 | 1.0023E-01 | -5.538E-02 | 8.9305E-03 | -1.354E-02 | -4.3263E-02 | 3.4271E-02 |
| 7 | -0.18759 | -1.4763E-01 | 4.05E-02 | 3.5562E-02 | 2.5052E-02 | -1.7954E-02 | -2.0469E-02 | 5.0169E-04 |
| 8 | 3.0593 | -1.8379E-01 | 1.0666E-01 | 9.5575E-03 | 1.4726E-02 | 9.9784E-03 | 2.5622E-03 | -6.3302E-03 |
| 9 | 7.2219 | 1.4736E-02 | -1.713E-02 | 2.3787E-02 | -1.6426E-03 | -5.8364E-03 | -1.6503E-03 | 2.0736E-03 |
| 10 | -4.8837 | -2.101E-02 | 5.2892E-02 | -1.3563E-02 | -3.5509E-03 | 5.2658E-04 | 3.5345E-04 | -3.0884E-05 |
| 11 | -4.778 | -4.6853E-02 | 9.8313E-03 | -3.739E-04 | -1.2591E-04 | 2.7123E-06 | 4.0169E-06 | -4.3226E-07 |
| 12 | -3.9337 | -4.0927E-02 | 8.5791E-03 | -9.0113E-04 | -2.5853E-05 | 1.4944E-05 | -8.2964E-07 | -3.7494E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.067 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 3.319 | mm | 0.0133 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays do not meet: the spot is about 50 µm at f/2 on the axis and larger in the field. R5 and
  R6 print the same A6 (1.0023E-01); in embodiment 3 the two differ, so one of them is probably a
  copy. With 0.07 for R6 or 0.13 for R5 the spot on the axis is below 20 µm, but the value cannot be
  proved. The aspheric terms are given as printed.
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Focal length: 3.348 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 2.
