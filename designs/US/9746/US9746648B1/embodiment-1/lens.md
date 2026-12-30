# Infrared lens, 4 elements, 1.241 mm, f/1.4

- lens: US9746648B1/embodiment-1
- source: US9746648B1
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.241
- f_number: 1.4
- half_field_deg: 30
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.241 mm at f/1.4, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | air |  |
| 2 | -1.191 | 0.283 | 1.5264 / 56.000 | asphere |
| 3 | -1.351 | 0.324 | air | asphere |
| 4 | infinity | -0.029 | air | stop |
| 5 | 2.447 | 0.59 | 1.5264 / 56.000 | asphere |
| 6 | -1.275 | 0.245 | air | asphere |
| 7 | -0.466 | 0.314 | 1.6149 / 23.970 | asphere |
| 8 | -0.574 | 0.03 | air | asphere |
| 9 | 0.716 | 0.402 | 1.5264 / 56.000 | asphere |
| 10 | 0.814 | 0.523 | air | asphere |
| 11 | infinity | 0.3 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.045 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.513 | 3.4675E-01 | -1.67E-01 | 1.002E+00 | -4.7244E+00 | 7.1116E+00 | -3.3428E+00 |
| 3 | -11.551 | 7.3313E-01 | 1.3668E-01 | -4.1742E+00 | 2.3873E+01 | -7.6178E+01 | 8.8096E+01 |
| 5 | 19.994 | 3.5677E-01 | -5.443E+00 | 4.6055E+01 | -3.2278E+02 | 1.093E+03 | -1.5526E+03 |
| 6 | -1.794 | -1.2603E-01 | -5.3692E-01 | -9.2919E+00 | 6.7894E+01 | -1.8645E+02 | 1.8268E+02 |
| 7 | -0.56473 | 2.4348E+00 | -1.4208E+01 | 7.422E+01 | -1.7154E+02 | 1.8039E+02 | -3.8878E+01 |
| 8 | -2.0111 | -4.6574E-01 | -9.1468E-01 | 9.2925E+00 | -1.659E+01 | 9.3225E+00 | 1.14E+00 |
| 9 | -6.5629 | 3.7808E-01 | -3.9923E+00 | 2.1204E+01 | -6.6285E+01 | 1.0542E+02 | -7.2418E+01 |
| 10 | -4.9315 | -4.0044E-01 | -1.3309E-01 | 3.8091E+00 | -1.3698E+01 | 1.6729E+01 | -7.1563E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.241 | mm | 0.00745 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.535, 1.636), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5264 in place
  of 1.535, 1.6149 in place of 1.636. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
