# Infrared lens, 4 elements, 1.24 mm, f/1.6

- lens: US9746648B1/embodiment-4
- source: US9746648B1
- example: Embodiment 4, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.24
- f_number: 1.6
- half_field_deg: 30
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.24 mm at f/1.6, with a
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
| 2 | -1.168 | 0.264 | 1.5264 / 56.000 | asphere |
| 3 | -1.312 | 0.352 | air | asphere |
| 4 | infinity | -0.029 | air | stop |
| 5 | 2.446 | 0.584 | 1.5264 / 56.000 | asphere |
| 6 | -1.277 | 0.258 | air | asphere |
| 7 | -0.465 | 0.308 | 1.6149 / 23.970 | asphere |
| 8 | -0.579 | 0.035 | air | asphere |
| 9 | 0.705 | 0.4 | 1.5264 / 56.000 | asphere |
| 10 | 0.831 | 0.507 | air | asphere |
| 11 | infinity | 0.3 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.045 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.9647 | 3.9072E-01 | -1.1987E-01 | 9.6614E-01 | -4.7391E+00 | 7.0416E+00 | -3.2699E+00 |
| 3 | -12.054 | 7.4385E-01 | 2.786E-01 | -3.6634E+00 | 2.3758E+01 | -8.0173E+01 | 9.2492E+01 |
| 5 | 20.599 | 3.5054E-01 | -5.3357E+00 | 4.6172E+01 | -3.2381E+02 | 1.0869E+03 | -1.5629E+03 |
| 6 | -1.793 | -1.268E-01 | -5.5462E-01 | -9.6077E+00 | 6.6698E+01 | -1.8747E+02 | 1.9073E+02 |
| 7 | -0.54846 | 2.4425E+00 | -1.4141E+01 | 7.4097E+01 | -1.7201E+02 | 1.8064E+02 | -3.1841E+01 |
| 8 | -2.0148 | -4.6566E-01 | -8.8766E-01 | 9.5108E+00 | -1.6301E+01 | 9.3283E+00 | -8.906E-01 |
| 9 | -6.6486 | 3.7894E-01 | -4.0054E+00 | 2.1171E+01 | -6.6049E+01 | 1.0616E+02 | -7.3791E+01 |
| 10 | -4.9356 | -4.7215E-01 | -1.4922E-01 | 4.0462E+00 | -1.3684E+01 | 1.6101E+01 | -6.7724E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.00744 | printed | lens table in text.md |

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
