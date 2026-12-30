# Mirror telescope for heat radiation and radar at once, 508 mm, f/2

- lens: US6919988B2/embodiment
- source: US6919988B2
- example: Table of the embodiment, in text.md
- type: infrared telescope
- elements: 2
- surfaces: even asphere, mirror
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 508
- f_number: 2
- wavelength_um: 10.0
- reading: AI

## Description

A seeker telescope by Raytheon for two kinds of radiation. The large first mirror collects both. The
second mirror lies on the back of a zinc selenide lens. It sends the heat radiation to the detector,
and the millimeter waves go through it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 254.
- Half field: 2.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -569.96076 | -215.50122 | mirror | primary mirror, stop |
| 2 | even asphere | 176.10074 | -4.86156 | 2.4066 | Mangin mirror, front, zinc selenide |
| 3 | even asphere | 511.27914 | 4.86156 | mirror | mirror on the back of the Mangin mirror |
| 4 | even asphere | 176.10074 | 80.29956 | air | Mangin mirror, front, second pass |
| 5 | even asphere | 38.1 | 38.1 | 2.4066 | immersion lens, zinc selenide |
| 6 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.5789 | -9.414133E-10 | 1.330177E-15 | -1.777941E-19 | 4.992598E-24 |
| 2 | -2.1952 | -2.41471E-08 | -2.694973E-11 | -6.832912E-15 | -3.041008E-18 |
| 3 | -1.6256 | 3.55323E-08 | -2.307166E-11 | 4.22633E-16 | -2.866938E-18 |
| 4 | -2.1952 | -2.41471E-08 | -2.694973E-11 | -6.832912E-15 | -3.041008E-18 |
| 5 | -0.9235 | 1.722212E-06 | 1.562672E-09 | -1.615497E-12 | 1.57902E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image inside the immersion lens |  | 38.1 | mm | 0.1 | printed | table, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is in inches. All lengths were multiplied by 25.4.
- The detector sits on the flat back of the immersion lens. The image distance is that inside the
  zinc selenide. The focal length as the angle in air times 508 mm is the printed one: 8.314 inches
  in the zinc selenide times its index gives 20.0 inches.
- The table was read by an AI from the text of the patent and traced before it was taken.
