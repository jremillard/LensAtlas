# Infrared lens, 3 elements, 1.076 mm, f/1.6

- lens: US10007096B2/embodiment-3
- source: US10007096B2
- example: Embodiment 3, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.076
- f_number: 1.6
- half_field_deg: 32.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Three-piece infrared single wavelength lens
system". It has 3 elements with 6 aspheric surfaces. The focal length is 1.076 mm at f/1.6, with a
half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.054 | air |  |
| 2 | infinity | 0.054 | air | stop |
| 3 | 0.876 | 0.358 | 1.535 / 56.000 | asphere |
| 4 | -37.188 | 0.211 | air | asphere |
| 5 | -0.412 | 0.213 | 1.6272 / 21.500 | asphere |
| 6 | -0.453 | 0.03 | air | asphere |
| 7 | 0.626 | 0.254 | 1.6272 / 21.500 | asphere |
| 8 | 0.764 | 0.333 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.167 | plane plate |
| 10 | infinity | 0.131 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.11143 | -2.6472E-01 | 2.4231E+00 | -3.215E+01 | 1.7801E+02 | -6.4089E+02 | 8.4568E+02 |
| 4 | 4558.4 | -4.3381E-01 | 1.0284E+01 | -1.4021E+02 | 9.7852E+02 | -3.3473E+03 | 4.1659E+03 |
| 5 | -0.50524 | 3.037E+00 | -1.0318E+01 | -1.4086E+01 | 8.879E+02 | -4.0655E+03 | 5.7099E+03 |
| 6 | -1.4714 | -4.9828E-01 | 6.5987E+00 | -7.6651E+01 | 4.6447E+02 | -1.0766E+03 | 8.5055E+02 |
| 7 | -12.397 | 2.6913E+00 | -2.3621E+01 | 1.2891E+02 | -4.6825E+02 | 9.5965E+02 | -8.6698E+02 |
| 8 | -6.4401 | -4.5859E-01 | 5.1313E+00 | -3.6777E+01 | 1.1797E+02 | -1.9549E+02 | 1.2566E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.076 | mm | 0.00646 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.544, 1.651), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5350 in place
  of 1.544, 1.6272 in place of 1.651. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
