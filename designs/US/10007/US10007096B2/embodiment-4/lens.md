# Infrared lens, 3 elements, 1.11 mm, f/1.4

- lens: US10007096B2/embodiment-4
- source: US10007096B2
- example: Embodiment 4, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.11
- f_number: 1.4
- half_field_deg: 32
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Three-piece infrared single wavelength lens
system". It has 3 elements with 6 aspheric surfaces. The focal length is 1.11 mm at f/1.4, with a
half field of 32 degrees.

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
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 0 | air | stop |
| 3 | 0.848 | 0.364 | 1.535 / 56.000 | asphere |
| 4 | -13.555 | 0.173 | air | asphere |
| 5 | -0.416 | 0.234 | 1.6115 / 23.900 | asphere |
| 6 | -0.445 | 0.03 | air | asphere |
| 7 | 0.612 | 0.236 | 1.6115 / 23.900 | asphere |
| 8 | 0.625 | 0.358 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.167 | plane plate |
| 10 | infinity | 0.131 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.068165 | -9.2855E-02 | -1.73E+00 | -1.1434E+01 | 3.105E+02 | -2.3349E+03 | 5.0324E+03 |
| 4 | -66.204 | -3.9781E-01 | -9.5082E-01 | 7.3878E+00 | 2.234E+00 | -1.616E+02 | 3.4273E+02 |
| 5 | -0.55086 | 2.8075E+00 | -1.438E+01 | 1.3482E+02 | -3.5346E+02 | 3.2516E+02 | -1.3212E+01 |
| 6 | -1.6842 | -4.237E-01 | 2.6819E+00 | 8.1475E+00 | -8.0008E+01 | 4.9479E+02 | -8.8479E+02 |
| 7 | -10.036 | 2.1256E+00 | -2.0101E+01 | 1.1789E+02 | -4.9289E+02 | 1.1501E+03 | -1.2123E+03 |
| 8 | -6.3872 | -2.1E-01 | 5.4441E-01 | -5.4072E+00 | -5.1579E+00 | 3.0434E+01 | -2.9698E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.00666 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.544, 1.635), but the printed focal lengths of the single
  lenses and of the whole lens do not fit these. Over all embodiments they ask for 1.5350 in place
  of 1.544, 1.6115 in place of 1.635. The plastics with these numbers have about such indices near
  0.94 µm. The lens is written with these calculated indices; the index of the filter plate is the
  printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
