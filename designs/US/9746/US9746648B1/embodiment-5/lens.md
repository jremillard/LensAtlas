# Infrared lens, 4 elements, 1.235 mm, f/1.4

- lens: US9746648B1/embodiment-5
- source: US9746648B1
- example: Embodiment 5, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.235
- f_number: 1.4
- half_field_deg: 30
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.235 mm at f/1.4, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | air |  |
| 2 | -2.034 | 0.267 | 1.5264 / 56.000 | asphere |
| 3 | -2.15 | 0.16 | air | asphere |
| 4 | infinity | -0.051 | air | stop |
| 5 | 2.329 | 0.564 | 1.5264 / 56.000 | asphere |
| 6 | -1.18 | 0.281 | air | asphere |
| 7 | -0.441 | 0.34 | 1.6149 / 23.970 | asphere |
| 8 | -0.515 | 0.031 | air | asphere |
| 9 | 0.671 | 0.278 | 1.5264 / 56.000 | asphere |
| 10 | 0.693 | 0.539 | air | asphere |
| 11 | infinity | 0.3 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.045 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -18.043 | 6.6669E-01 | -6.2719E-01 | -5.0887E-01 | 9.1321E-01 | -6.6663E-01 | -9.2318E-01 |
| 3 | -56.553 | 1.7321E+00 | -4.1744E+00 | 1.8928E+01 | -7.1236E+01 | 8.5793E+01 | -1.3735E+01 |
| 5 | 20.226 | 1.0525E+00 | -6.4427E+00 | 1.9822E+01 | -1.0535E+02 | 4.627E+02 | -1.1647E+03 |
| 6 | -1.4223 | 1.0442E-01 | -2.474E+00 | 9.8575E+00 | -1.7606E+00 | -9.6635E+01 | 1.4383E+02 |
| 7 | -0.54258 | 1.9915E+00 | -1.3391E+00 | -2.4476E+01 | 2.3534E+02 | -7.1022E+02 | 7.9108E+02 |
| 8 | -1.937 | -1.2388E+00 | 9.2976E+00 | -4.8885E+01 | 1.441E+02 | -2.1573E+02 | 1.3298E+02 |
| 9 | -6.4064 | -4.5053E-01 | 6.7284E+00 | -4.0043E+01 | 1.1277E+02 | -1.6405E+02 | 9.4888E+01 |
| 10 | -4.8447 | -1.3636E+00 | 9.3323E+00 | -3.8227E+01 | 8.6191E+01 | -1.0487E+02 | 5.3155E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.235 | mm | 0.00741 | printed | lens table in text.md |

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
