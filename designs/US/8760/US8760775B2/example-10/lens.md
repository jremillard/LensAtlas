# Miniature camera lens, 5 elements, 3.73 mm, f/2.77

- lens: US8760775B2/example-10
- source: US8760775B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm
at f/2.77.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.77 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1992 | 0.4445 | 1.533914 / 55.89 | element 1, asphere |
| 2 | 186.0192 | 0.1 | air | asphere |
| 3 | -2.4231 | 0.3499 | 1.633506 / 23.63 | element 2, asphere |
| 4 | -77.7023 | 0.1245 | air | asphere |
| 5 | 2.6169 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 6.3640 | 0.6762 | air | asphere |
| 7 | 5.8574 | 0.4999 | 1.533914 / 55.89 | element 4, asphere |
| 8 | 0.9552 | 0.0999 | air | asphere |
| 9 | 1.2695 | 0.3998 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 2.0882 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.281969 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.36424 | -1.453049E-01 | 2.696712E+00 | -1.173094E+01 | 5.881596E+01 | -2.694325E+02 | 8.034752E+02 | -1.203561E+03 | -5.823002E+01 | 2.84513E+03 | -2.238472E+03 | -4.600722E+03 | 1.000565E+04 | -7.162798E+03 | 1.819016E+03 |
| 2 | -59.62706 | -6.368449E-02 | 3.487644E-01 | -2.75246E+00 | 9.814725E+00 | -3.13293E+01 | 8.063253E+01 | -2.958221E+01 | -6.429228E+02 | 2.32177E+03 | -3.969057E+03 | 3.877632E+03 | -2.288775E+03 | 8.659516E+02 | -1.965573E+02 |
| 3 | -96.65256 | 1.537004E-01 | -2.019703E+00 | 3.913681E+00 | 4.447128E+00 | -2.277567E+01 | 1.230075E+01 | 4.168035E+01 | -3.283222E+01 | -5.800843E+01 | -3.597961E+00 | 1.988993E+02 | -1.705706E+02 | -5.713859E+00 | 3.415119E+01 |
| 4 | 5.802951 | 3.524475E-02 | -6.011007E-01 | 1.090528E+00 | 2.007496E+00 | -5.054468E+00 | -3.043355E+00 | 3.293073E+01 | -6.923816E+01 | 7.632446E+01 | -5.719001E+01 | 4.499996E+01 | -1.865879E+01 | -1.759335E+01 | 1.3968E+01 |
| 5 | -101 | -7.220532E-02 | 6.411465E-01 | -3.975474E+00 | 9.99289E+00 | -1.351219E+01 | 7.407089E+00 | 3.453274E+00 | 1.57206E+01 | -6.037336E+01 | 2.50529E+01 | 8.526076E+01 | -8.85684E+01 | 3.685518E+00 | 1.540239E+01 |
| 6 | -3.121456 | 1.643911E-02 | -3.635424E-01 | -6.697115E-02 | -7.880299E-01 | 4.926581E+00 | -5.461118E+00 | -3.821032E+00 | 2.72252E+00 | 1.697318E+01 | -9.78397E+00 | -2.683117E+01 | 2.913355E+01 | -3.310012E+00 | -3.345215E+00 |
| 7 | -100.5514 | -1.18638E-01 | -3.624967E-03 | -2.16024E+00 | 5.220344E+00 | -2.714552E+00 | -5.713878E+00 | -1.573289E-01 | 1.107374E+01 | 3.657656E+00 | -1.302345E+01 | -1.607939E+01 | 3.235545E+01 | -1.479291E+01 | 1.528057E+00 |
| 8 | -12.16475 | -5.216901E-01 | 9.619701E-02 | -1.333915E-01 | 3.619798E-01 | -9.31397E-01 | 9.514933E-01 | -3.089322E-03 | -3.952526E-01 | -4.745963E-02 | 2.156599E-01 | -5.014497E-03 | -6.491661E-02 | 1.557138E-02 | 1.125423E-03 |
| 9 | -35.42229 | -1.008795E-01 | -1.349945E+00 | -3.214075E-03 | 3.224381E+00 | -2.099298E+00 | -7.622673E-01 | 8.201454E-01 | -1.139213E-01 | 2.624357E-01 | -2.724135E-01 | 1.566223E-02 | 6.913282E-02 | -2.864559E-02 | 3.540012E-03 |
| 10 | -4.350706 | 3.768165E-02 | -1.47278E+00 | 1.595263E+00 | 9.833755E-01 | -2.354066E+00 | 9.588273E-01 | 2.156012E-01 | -1.504308E-01 | 9.937997E-03 | -6.229863E-02 | 5.217071E-02 | -1.044471E-02 | -1.385369E-03 | 4.857493E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.282 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
