# Infrared camera lens for distance measurement, 3 elements, f/1.4

- lens: US12174344B2/embodiment-5
- source: US12174344B2
- example: Embodiment 5, in text.md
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
| 1 | 2.185 | 1.3 | 1.641 / 19.5 | element 1, stop, asphere |
| 2 | 3.78 | 0.18 | air | asphere |
| 3 | -14.629 | 0.35 | 1.641 / 19.5 | element 2, asphere |
| 4 | -14.607 | 0.17 | air | asphere |
| 5 | 0.904 | 0.54 | 1.525 / 56 | element 3, asphere |
| 6 | 1.309 | 0.31 | air | asphere |
| 7 | infinity | 0.21 | 1.508 / 64.2 | plate |
| 8 | infinity | 0.92 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.89292 | -1.4416E-01 | 1.22412E+00 | -7.26261E+00 | 2.48606E+01 | -5.26854E+01 | 6.97186E+01 | -5.60197E+01 | 2.49685E+01 | -4.73068E+00 |
| 2 | 6.08065 | -1.6002E-01 | 6.7706E-01 | -3.03636E+00 | 6.41142E+00 | -6.95928E+00 | 4.1676E-01 | 7.93293E+00 | -7.7837E+00 | 2.35119E+00 |
| 3 | 99 | -2.563E-01 | 1.12034E+00 | -3.16783E+00 | 6.27328E+00 | -1.1095E+01 | 1.56739E+01 | -1.31026E+01 | 5.39975E+00 | -8.114E-01 |
| 4 | 99 | -9.5027E-01 | 2.84742E+00 | -5.12444E+00 | 1.85364E+00 | 1.73678E+01 | -4.80981E+01 | 6.13319E+01 | -3.9794E+01 | 1.05634E+01 |
| 5 | -4.0071 | -5.7629E-01 | 1.79281E+00 | -5.26837E+00 | 1.11751E+01 | -1.61154E+01 | 1.51407E+01 | -8.79099E+00 | 2.84415E+00 | -3.8974E-01 |
| 6 | -12.6281 | 3.935E-01 | -1.26383E+00 | 2.09907E+00 | -2.25944E+00 | 1.59068E+00 | -7.2349E-01 | 2.0354E-01 | -3.21E-02 | 2.16E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power_element1 | refractive power of element 1 in air |  | 0.16 | 1/mm | 0.006 | printed | the text below table 10 of text.md |
| power_element3 | refractive power of element 3 in air |  | 0.26 | 1/mm | 0.006 | printed | the text below table 10 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no field. The table gives a focal length of 2.747 mm. The
  printed refractive powers of the single lenses follow from the table.
- The last thickness is the sum of the two printed ones, 0.89 and 0.03 mm.
- At 940 nm: rays on the axis that fill 75 % of the aperture meet within 5 micrometers (rms) at the
  printed image plane, and at 20 degrees rays that fill half of it within 16. Rays near the edge of
  the full aperture at large angles do not meet, a real lens has to block them.
- Refractive power of element 2: the text prints -0.0004 per mm, the table gives 0.0005. Both are
  practically zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
