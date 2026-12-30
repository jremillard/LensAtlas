# Headset eyepiece, 3 elements, 24.1 mm

- lens: US12736789B2/embodiment-1
- source: US12736789B2
- example: Embodiment 1, in text.md
- type: headset eyepiece
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.1
- f_number: not given
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by AAC Raytech from the patent "Optical module and VR device". It has 3 elements
and five aspheric surfaces. The focal length is about 24.1 mm, with a half field of 52.5 degrees.
The light is reflected twice between a half mirror and a reflecting polarizer, so the eyepiece is
short.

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
- Aperture: 4 mm diameter at the stop.
- Half field: 52.5 degrees.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | sphere | infinity | 4.002 | 1.544 / 56.276843 | element 1 |
| 3 | even asphere | -69.279 | 0.7 | air |  |
| 4 | even asphere | 269.657 | 2 | 1.658 / 21.002678 | element 2 |
| 5 | even asphere | 68.887 | 0.782 | air |  |
| 6 | even asphere | 1212.268 | 7.211 | 1.544 / 56.276843 | element 3 |
| 7 | even asphere | -80.155 | -7.211 | mirror | half mirror |
| 8 | even asphere | 1212.268 | -0.782 | air |  |
| 9 | even asphere | 68.887 | -2 | 1.658 / 21.002678 | element 2, passed again |
| 10 | even asphere | 269.657 | -0.7 | air |  |
| 11 | even asphere | -69.279 | -4.002 | 1.544 / 56.276843 | element 1, passed again |
| 12 | sphere | infinity | 4.002 | mirror | reflecting polarizer |
| 13 | even asphere | -69.279 | 0.7 | air |  |
| 14 | even asphere | 269.657 | 2 | 1.658 / 21.002678 | element 2, passed again |
| 15 | even asphere | 68.887 | 0.782 | air |  |
| 16 | even asphere | 1212.268 | 7.211 | 1.544 / 56.276843 | element 3, passed again |
| 17 | even asphere | -80.155 | 4.647 | air | to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -84.2 | -2.8E-05 | -1.45E-06 | 6.23E-08 | -1.05E-09 | 1.04E-11 | -6.75E-14 | 3.05E-16 | -9.75E-19 | 2.23E-21 | -3.6E-24 | 4.02E-27 | -2.94E-30 | 1.27E-33 | -2.43E-37 |
| 4 | 57.7 | -1.94E-04 | 2.99E-06 | -6.13E-09 | -3.62E-10 | 5.67E-12 | -4.56E-14 | 2.36E-16 | -8.35E-19 | 2.07E-21 | -3.6E-24 | 4.3E-27 | -3.35E-30 | 1.54E-33 | -3.16E-37 |
| 5 | -99 | -4.13E-04 | 1.39E-05 | -2.44E-07 | 2.66E-09 | -1.94E-11 | 9.79E-14 | -3.52E-16 | 9.13E-19 | -1.7E-21 | 2.27E-24 | -2.09E-27 | 1.26E-30 | -4.45E-34 | 6.85E-38 |
| 6 | 73 | -2.25E-04 | 1.03E-05 | -2.02E-07 | 2.32E-09 | -1.73E-11 | 8.85E-14 | -3.22E-16 | 8.46E-19 | -1.62E-21 | 2.23E-24 | -2.16E-27 | 1.39E-30 | -5.38E-34 | 9.36E-38 |
| 7 | -48.1 | 1.11E-05 | -2.9E-07 | 3.71E-09 | -4.14E-11 | 3.72E-13 | -2.42E-15 | 1.1E-17 | -3.56E-20 | 8.14E-23 | -1.31E-25 | 1.46E-28 | -1.07E-31 | 4.63E-35 | -9E-39 |
| 8 | 73 | -2.25E-04 | 1.03E-05 | -2.02E-07 | 2.32E-09 | -1.73E-11 | 8.85E-14 | -3.22E-16 | 8.46E-19 | -1.62E-21 | 2.23E-24 | -2.16E-27 | 1.39E-30 | -5.38E-34 | 9.36E-38 |
| 9 | -99 | -4.13E-04 | 1.39E-05 | -2.44E-07 | 2.66E-09 | -1.94E-11 | 9.79E-14 | -3.52E-16 | 9.13E-19 | -1.7E-21 | 2.27E-24 | -2.09E-27 | 1.26E-30 | -4.45E-34 | 6.85E-38 |
| 10 | 57.7 | -1.94E-04 | 2.99E-06 | -6.13E-09 | -3.62E-10 | 5.67E-12 | -4.56E-14 | 2.36E-16 | -8.35E-19 | 2.07E-21 | -3.6E-24 | 4.3E-27 | -3.35E-30 | 1.54E-33 | -3.16E-37 |
| 11 | -84.2 | -2.8E-05 | -1.45E-06 | 6.23E-08 | -1.05E-09 | 1.04E-11 | -6.75E-14 | 3.05E-16 | -9.75E-19 | 2.23E-21 | -3.6E-24 | 4.02E-27 | -2.94E-30 | 1.27E-33 | -2.43E-37 |
| 13 | -84.2 | -2.8E-05 | -1.45E-06 | 6.23E-08 | -1.05E-09 | 1.04E-11 | -6.75E-14 | 3.05E-16 | -9.75E-19 | 2.23E-21 | -3.6E-24 | 4.02E-27 | -2.94E-30 | 1.27E-33 | -2.43E-37 |
| 14 | 57.7 | -1.94E-04 | 2.99E-06 | -6.13E-09 | -3.62E-10 | 5.67E-12 | -4.56E-14 | 2.36E-16 | -8.35E-19 | 2.07E-21 | -3.6E-24 | 4.3E-27 | -3.35E-30 | 1.54E-33 | -3.16E-37 |
| 15 | -99 | -4.13E-04 | 1.39E-05 | -2.44E-07 | 2.66E-09 | -1.94E-11 | 9.79E-14 | -3.52E-16 | 9.13E-19 | -1.7E-21 | 2.27E-24 | -2.09E-27 | 1.26E-30 | -4.45E-34 | 6.85E-38 |
| 16 | 73 | -2.25E-04 | 1.03E-05 | -2.02E-07 | 2.32E-09 | -1.73E-11 | 8.85E-14 | -3.22E-16 | 8.46E-19 | -1.62E-21 | 2.23E-24 | -2.16E-27 | 1.39E-30 | -5.38E-34 | 9.36E-38 |
| 17 | -48.1 | 1.11E-05 | -2.9E-07 | 3.71E-09 | -4.14E-11 | 3.72E-13 | -2.42E-15 | 1.1E-17 | -3.56E-20 | 8.14E-23 | -1.31E-25 | 1.46E-28 | -1.07E-31 | 4.63E-35 | -9E-39 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.1 | mm | 0.25 | printed | TTL / (TTL/f), embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed itself; the text gives TTL = 14.695 mm and TTL/f = 0.61, so it is
  24.1 mm.
- The text also names settings for 4 and 7 dioptres, but prints no distances for them.
- The aspheric terms are printed with three digits up to r^30. On the axis the image is sharp (0.004
  mm). Beyond about 15 degrees the rounding of these terms alone spreads the rays by a millimetre or
  more, so rays far off the axis are not a test of this table.
- The table was read by an AI from the text of the patent and traced before it was taken.
