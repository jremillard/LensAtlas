# Infrared camera lens for distance measurement, 3 elements, f/1.4

- lens: US12174344B2/embodiment-4
- source: US12174344B2
- example: Embodiment 4, in text.md
- type: infrared camera lens for distance measurement
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.94
- reading: AI

## Description

An infrared camera lens for distance measurement by Sekonix Co., Ltd. from the patent "Small lens
system for TOF". It has 3 elements and six aspheric surfaces. It is the camera lens of a
time-of-flight system, which measures distances with infrared light of 940 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent prints no wavelength for the indices. They are the ones at 940 nm, the working
  wavelength: BK7 has 1.508 there, not at the d line. The Abbe numbers are those at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.4 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.079 | 1.1 | 1.641 / 19.5 | element 1, stop, asphere |
| 2 | 3.228 | 0.2 | air | asphere |
| 3 | 54.039 | 0.46 | 1.641 / 19.5 | element 2, asphere |
| 4 | 296.106 | 0.18 | air | asphere |
| 5 | 0.819 | 0.44 | 1.525 / 56 | element 3, asphere |
| 6 | 1.148 | 0.31 | air | asphere |
| 7 | infinity | 0.21 | 1.508 / 64.2 | plate |
| 8 | infinity | 1.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.15253 | -1.1917E-01 | 9.9569E-01 | -6.09757E+00 | 2.10599E+01 | -4.44588E+01 | 5.80494E+01 | -4.57323E+01 | 1.99011E+01 | -3.67085E+00 |
| 2 | 4.95267 | -1.7022E-01 | 5.2937E-01 | -3.12037E+00 | 1.00518E+01 | -2.26249E+01 | 3.30258E+01 | -2.84936E+01 | 1.31057E+01 | -2.47836E+00 |
| 3 | 99 | -3.0363E-01 | 1.69869E+00 | -8.16017E+00 | 2.67535E+01 | -6.00172E+01 | 8.75928E+01 | -7.69221E+01 | 3.65873E+01 | -7.23018E+00 |
| 4 | 99 | -9.4271E-01 | 2.52199E+00 | -3.18689E+00 | -5.99465E+00 | 3.87468E+01 | -8.56632E+01 | 1.0165E+02 | -6.37256E+01 | 1.65685E+01 |
| 5 | -3.59614 | -3.8647E-01 | 6.5309E-01 | -1.59769E+00 | 3.18388E+00 | -4.238E+00 | 3.58574E+00 | -1.84234E+00 | 5.2268E-01 | -6.265E-02 |
| 6 | -6.23702 | 3.2665E-01 | -1.36214E+00 | 2.59088E+00 | -3.15832E+00 | 2.56428E+00 | -1.38217E+00 | 4.7544E-01 | -9.455E-02 | 8.27E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power_element1 | refractive power of element 1 in air |  | 0.15 | 1/mm | 0.006 | printed | the text below table 8 of text.md |
| power_element3 | refractive power of element 3 in air |  | 0.27 | 1/mm | 0.006 | printed | the text below table 8 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no field. The table gives a focal length of 2.745 mm. The
  printed refractive powers of the single lenses follow from the table.
- The last thickness is the sum of the two printed ones, 0.98 and 0.03 mm.
- At 940 nm: rays on the axis that fill 75 % of the aperture meet within 13 micrometers (rms) at the
  printed image plane, and at 20 degrees rays that fill half of it within 15. Rays near the edge of
  the full aperture at large angles do not meet, a real lens has to block them.
- Refractive power of element 2: the text prints -0.0003 per mm, the table gives 0.0097. The number
  is too small to matter, and the text repeats the one of embodiment 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
