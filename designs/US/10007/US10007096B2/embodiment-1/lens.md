# Infrared lens, 3 elements, 1.192 mm, f/1.4

- lens: US10007096B2/embodiment-1
- source: US10007096B2
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.192
- f_number: 1.4
- half_field_deg: 30
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Three-piece infrared single wavelength lens
system". It has 3 elements with 6 aspheric surfaces. The focal length is 1.192 mm at f/1.4, with a
half field of 30 degrees.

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
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.002 | air |  |
| 2 | infinity | -0.002 | air | stop |
| 3 | 0.866 | 0.398 | 1.535 / 56.000 | asphere |
| 4 | -107.896 | 0.215 | air | asphere |
| 5 | -0.412 | 0.221 | 1.6272 / 21.500 | asphere |
| 6 | -0.454 | 0.03 | air | asphere |
| 7 | 0.658 | 0.256 | 1.6272 / 21.500 | asphere |
| 8 | 0.707 | 0.379 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.167 | plane plate |
| 10 | infinity | 0.131 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.16561 | -1.7783E-01 | 2.2848E+00 | -5.817E+01 | 5.3783E+02 | -2.3081E+03 | 3.4798E+03 |
| 4 | 90.001 | -3.8297E-01 | 7.717E+00 | -1.3481E+02 | 1.0727E+03 | -3.8622E+03 | 4.9505E+03 |
| 5 | -0.50677 | 2.8597E+00 | -5.9554E+00 | -6.6323E+01 | 1.1671E+03 | -4.7624E+03 | 6.3678E+03 |
| 6 | -1.5487 | -4.3135E-01 | 5.6008E+00 | -5.8963E+01 | 3.4446E+02 | -7.4388E+02 | 5.0956E+02 |
| 7 | -11.929 | 2.0091E+00 | -2.1131E+01 | 1.1419E+02 | -3.9602E+02 | 7.4075E+02 | -6.2921E+02 |
| 8 | -6.9879 | -5.2294E-01 | 1.5078E+00 | -1.1792E+01 | 3.2929E+01 | -5.7999E+01 | 4.4847E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.192 | mm | 0.00715 | printed | lens table in text.md |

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
