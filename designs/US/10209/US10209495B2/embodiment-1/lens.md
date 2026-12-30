# Infrared lens, 4 elements, 2.962 mm, f/2

- lens: US10209495B2/embodiment-1
- source: US10209495B2
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.962
- f_number: 2
- half_field_deg: 39.35
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.962 mm at f/2, with a
half field of 39.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.121 | air |  |
| 2 | infinity | -0.121 | air | stop |
| 3 | 1.679 | 0.505 | 1.6235 / 21.5 | asphere |
| 4 | 7.786 | 0.537 | air | asphere |
| 5 | -2.034 | 0.321 | 1.6235 / 21.5 | asphere |
| 6 | -2.137 | 0.192 | air | asphere |
| 7 | -1.149 | 0.506 | 1.6235 / 21.5 | asphere |
| 8 | -1.714 | 0.114 | air | asphere |
| 9 | 0.94 | 0.566 | 1.6235 / 21.5 | asphere |
| 10 | 1.008 | 0.748 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.365 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -6.5267 | 1.5932E-01 | -1.7613E-01 | 1.113E-01 | -1.9622E-01 | 2.1483E-01 | -2.4444E-01 |
| 4 | -146.95 | -3.5706E-02 | -1.5804E-01 | 1.1179E-01 | -4.6607E-01 | 6.1997E-01 | -3.194E-01 |
| 5 | 1.7206 | -4.4303E-02 | -7.2587E-01 | 9.3403E-01 | -2.9247E-01 | 9.2081E-01 | -8.8603E-01 |
| 6 | -0.74764 | 6.3123E-01 | -1.8345E+00 | 2.1178E+00 | -1.3417E+00 | 9.0257E-01 | -3.499E-01 |
| 7 | -14.421 | 6.7506E-01 | -1.5336E+00 | 1.865E+00 | -1.9667E+00 | 1.4346E+00 | -4.3944E-01 |
| 8 | -25.963 | -1.5436E-01 | 2.8477E-01 | -3.2527E-01 | 8.4559E-02 | 5.6954E-02 | -2.5442E-02 |
| 9 | -0.95152 | -3.6503E-01 | 1.9124E-01 | -1.0483E-01 | 4.1103E-02 | -8.528E-03 | 6.87E-04 |
| 10 | -0.79897 | -3.2051E-01 | 1.2196E-01 | -4.2205E-02 | 8.672E-03 | -8.51E-04 | 1.1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.962 | mm | 0.01777 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.65), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6235 in place of 1.65.
  The plastics with these numbers have about such indices near 0.94 µm. The lens is written with
  these calculated indices; the index of the filter plate is the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
