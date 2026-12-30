# Infrared lens, 4 elements, 1.813 mm, f/1.8

- lens: US10288851B2/embodiment-3
- source: US10288851B2
- example: Embodiment 3, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.813
- f_number: 1.8
- half_field_deg: 42.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.813 mm at f/1.8, with a
half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 µm, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.073 | air |  |
| 2 | infinity | -0.073 | air | stop |
| 3 | 1.063 | 0.459 | 1.5275 / 56.000 | asphere |
| 4 | 3.77 | 0.289 | air | asphere |
| 5 | -1.947 | 0.407 | 1.6157 / 23.970 | asphere |
| 6 | -0.639 | 0.032 | air | asphere |
| 7 | -0.707 | 0.307 | 1.5275 / 56.000 | asphere |
| 8 | -1.004 | 0.031 | air | asphere |
| 9 | 1.111 | 0.335 | 1.5275 / 56.000 | asphere |
| 10 | 0.56 | 0.678 | air | asphere |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.43772 | 3.0634E-02 | -1.5479E+00 | 1.3597E+01 | -6.7572E+01 | 1.5447E+02 | -1.308E+02 |
| 4 | 8.1615 | -3.3884E-02 | 3.0336E-01 | -2.4443E+00 | 3.5695E-01 | -7.5217E-03 | 2.2889E+00 |
| 5 | 4.3595 | 3.5555E-02 | -3.6641E+00 | 1.3055E+01 | -1.4214E+01 | -8.0817E+00 | 1.7803E+01 |
| 6 | -0.77595 | -1.4214E-01 | 2.4741E+00 | -5.8714E+00 | 7.4533E+00 | -2.097E+00 | 1.7837E+00 |
| 7 | -0.22013 | 1.0176E+00 | -2.7095E+00 | 2.5084E+01 | -8.186E+01 | 1.1595E+02 | -5.9978E+01 |
| 8 | -3.5291 | 1.9415E-01 | -2.7637E-01 | 1.8891E+00 | -5.3143E+00 | 5.6695E+00 | -2.1332E+00 |
| 9 | -45.011 | -2.4745E-03 | -3.1146E-01 | 3.5957E-01 | -1.3117E-01 | 9.2867E-03 | 2.012E-03 |
| 10 | -6.9434 | 4.5947E-02 | -3.9585E-01 | 5.2385E-01 | -3.8029E-01 | 1.4139E-01 | -2.0783E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.813 | mm | 0.01088 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.535, 1.636), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5275 in place
  of 1.535, 1.6157 in place of 1.636. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
