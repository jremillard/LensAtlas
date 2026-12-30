# Infrared projection lens, 3 elements, 4.21 mm, f/2.84

- lens: US11635599B2/embodiment-2
- source: US11635599B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.21
- f_number: 2.84
- half_field_deg: 6.8
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements with 6 aspheric surfaces. The focal length is
4.21 mm at f/2.84, with a half field of 6.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.406 | air |  |
| 2 | infinity | -0.406 | air | stop |
| 3 | 0.827 | 0.829 | 1.62 / 22.5 | asphere |
| 4 | 1.302 | 0.248 | air | asphere |
| 5 | 0.668 | 0.263 | 1.62 / 22.5 | asphere |
| 6 | 0.302 | 1.003 | air | asphere |
| 7 | -2.374 | 0.482 | 1.62 / 22.5 | asphere |
| 8 | -0.832 | 0.503 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.56933 | -4.4723E-02 | 7.8899E-01 | -8.5113E-01 | -5.2859E+00 | 2.6305E+01 | -4.3439E+01 | 2.68E+01 |
| 4 | -64.109 | 7.0392E-01 | -1.9684E+00 | -8.4112E-01 | 3.7495E+01 | 2.5047E+01 | -7.3162E+02 | 1.5197E+03 |
| 5 | -12.605 | -1.6827E+00 | -4.5415E+00 | 1.5233E+01 | 1.3264E+02 | -2.5433E+02 | -4.9948E+03 | 1.7181E+04 |
| 6 | -0.53884 | -8.1457E+00 | 4.1344E+01 | -3.8341E+02 | 2.8606E+03 | -7.0404E+03 | -9.0046E+04 | 5.3015E+05 |
| 7 | 15.905 | -4.5233E-01 | 2.2066E+00 | -5.0738E+01 | 4.2878E+02 | -2.0067E+03 | 4.4923E+03 | -3.4142E+03 |
| 8 | -0.11935 | -4.4631E-01 | 1.5716E+00 | -9.2085E+00 | 2.3237E+01 | -2.0087E+01 | -5.3768E+01 | 9.885E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.021 | printed | Table 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.64). The printed focal lengths of the single elements do
  not fit these: over all embodiments they give 1.6200 for 1.64. The indices fit plastics at about
  0.94 um. The lens is written with these calculated indices; with them the printed focal length and
  image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
