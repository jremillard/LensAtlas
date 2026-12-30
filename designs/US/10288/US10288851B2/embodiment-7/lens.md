# Infrared lens, 4 elements, 1.697 mm, f/1.6

- lens: US10288851B2/embodiment-7
- source: US10288851B2
- example: Embodiment 7, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.697
- f_number: 1.6
- half_field_deg: 42.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.697 mm at f/1.6, with a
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
| 1 | infinity | 0.058 | air |  |
| 2 | infinity | -0.058 | air | stop |
| 3 | 1.263 | 0.428 | 1.5275 / 56.000 | asphere |
| 4 | 12.374 | 0.329 | air | asphere |
| 5 | -1.596 | 0.523 | 1.6157 / 23.970 | asphere |
| 6 | -0.681 | 0.032 | air | asphere |
| 7 | -0.696 | 0.348 | 1.5275 / 56.000 | asphere |
| 8 | -0.684 | 0.03 | air | asphere |
| 9 | 1.037 | 0.301 | 1.5275 / 56.000 | asphere |
| 10 | 0.501 | 0.735 | air | asphere |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.60776 | -1.353E-01 | 5.767E-01 | -1.4823E+00 | -6.724E+00 | 3.2157E+01 | -3.2192E+01 |
| 4 | 130.75 | 1.1483E-01 | -2.5576E+00 | 1.4563E+01 | -4.4376E+01 | 6.4593E+01 | -2.979E+01 |
| 5 | 3.3804 | -1.7176E-01 | -5.3634E+00 | 2.6733E+01 | -7.1231E+01 | 1.203E+02 | -8.2568E+01 |
| 6 | -0.73601 | -2.1319E+00 | 1.3916E+01 | -4.2475E+01 | 7.0267E+01 | -5.7655E+01 | 1.841E+01 |
| 7 | -0.41389 | -2.0462E+00 | 1.9555E+01 | -6.1526E+01 | 1.0278E+02 | -8.8429E+01 | 3.1389E+01 |
| 8 | -2.0049 | 7.0824E-01 | -2.9204E+00 | 6.9669E+00 | -1.1286E+01 | 1.0296E+01 | -3.6368E+00 |
| 9 | -7.0955 | 2.3388E-02 | -1.338E+00 | 2.1088E+00 | -1.4155E+00 | 4.5819E-01 | -5.875E-02 |
| 10 | -3.3474 | -2.5029E-01 | -3.7454E-02 | 1.6118E-01 | -1.012E-01 | 2.514E-02 | -2.0208E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.697 | mm | 0.01018 | printed | lens table in text.md |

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
