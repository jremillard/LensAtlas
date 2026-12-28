# Wide-angle lens, 5 elements, 1.025 mm, f/2.41

- lens: US9519121B2/example-5
- source: US9519121B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.025
- f_number: 2.41
- half_field_deg: 101.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 5 elements and 6 aspheric surfaces. The focal length is 1.025 mm at f/2.41, with a half field of
101.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 101.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.42525 | 0.79999 | 1.7725 / 49.6 | element 1 |
| 2 | 2.6 | 1.61201 | air |  |
| 3 | -1.85939 | 0.59999 | 1.53391 / 55.89 | element 2, asphere |
| 4 | 1.35415 | 0.50001 | air | asphere |
| 5 | 1.09982 | 1.43438 | 1.61399 / 25.53 | element 3, asphere |
| 6 | 10854.61951 | 0.05602 | air | asphere |
| 7 | infinity | 0.21808 | air | stop |
| 8 | -11108.3856 | 1.45105 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -0.95256 | 0.15 | air | asphere |
| 10 | -2 | 0.3 | 1.61399 / 25.53 | element 5 |
| 11 | -3 | 1.35861 | air |  |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.01444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.5023181E-01 | -9.3932493E-02 | 1.2561983E-02 | 3.2154938E-04 | -2.8048147E-03 | 1.4662788E-03 | 2.38506E-04 |
| 4 | -1 | 4.0321693E-01 | -5.2466238E-01 | 3.6325129E-01 | 3.3530135E-01 | -2.8958788E-01 | -2.5192183E-01 | -2.7470282E-04 |
| 5 | -1 | 9.9931396E-02 | -2.3934166E-01 | 3.2114874E-01 | -1.7237073E-02 | -2.656535E-01 | 3.4887488E-01 | -6.8708574E-02 |
| 6 | -1 | -2.2403821E-02 | 2.4201267E-01 | -5.5690005E-01 | 1.0985354E-01 | 2.8073053E+00 | -1.5637199E+00 | -4.5714611E+00 |
| 8 | -1 | -2.7988714E-02 | 4.3176199E-01 | -5.8120499E+00 | 2.5141262E+01 | -5.712804E+01 | 9.8047656E+01 | -2.8733452E+02 |
| 9 | -1 | 1.0803724E-01 | -7.6109474E-01 | 2.437499E+00 | -3.8691072E+00 | 1.8638788E+00 | 8.8796132E-01 | 1.0926699E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -8.5493146E-05 | -2.8221934E-05 | -1.2764814E-05 | -6.9990205E-06 | 1.263793E-06 | 5.9308163E-07 | 1.6566148E-07 |
| 4 | 2.939285E-01 | 9.1200029E-02 | 3.7636025E-02 | -7.1301313E-02 | -9.111057E-02 | -7.3470329E-02 | -1.4870339E-02 |
| 5 | -3.8460952E-02 | 8.1726527E-02 | -4.9004431E-02 | -1.7460284E-01 | 5.1043026E-02 | 8.6442578E-03 | 3.6831358E-02 |
| 6 | -4.6275436E+00 | 1.7635608E+01 | 9.7256466E+00 | 1.1742591E-01 | -9.2748988E+00 | -7.188009E+01 | -6.2246286E+01 |
| 8 | 7.0022843E+02 | 4.1438722E+02 | -6.3600851E+03 | 1.1646933E+04 | -4.4109953E+03 | 4.6015339E+03 | -3.2767135E+04 |
| 9 | -1.5884958E+00 | -4.6631212E+00 | 6.5151047E+00 | -1.5934009E+00 | 1.3844643E-02 | -6.2599934E-01 | -1.9502706E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -3.8857669E-07 | -1.4021023E-07 | -3.0967425E-10 | 1.0406166E-07 |
| 4 | 6.3179927E-02 | -1.1058867E-02 | 5.1120641E-02 | -3.0855002E-02 |
| 5 | 8.9751309E-02 | 4.3668094E-02 | -1.9198279E-02 | -6.8316937E-02 |
| 6 | -1.1794938E+02 | 6.5664446E+02 | -2.3634654E+02 | -1.8934371E+02 |
| 8 | 1.7345852E+04 | 7.362087E+04 | -1.0558476E+05 | 4.1132977E+04 |
| 9 | -3.5136207E-01 | 6.966863E-01 | -1.7372199E-01 | -3.7382851E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.025 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
