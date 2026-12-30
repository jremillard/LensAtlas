# Infrared lens, 4 elements, 1.137 mm, f/1.6

- lens: US9746648B1/embodiment-3
- source: US9746648B1
- example: Embodiment 3, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.137
- f_number: 1.6
- half_field_deg: 32.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 1.137 mm at f/1.6, with a
half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | air |  |
| 2 | -0.761 | 0.311 | 1.5264 / 56.000 | asphere |
| 3 | -0.947 | 0.308 | air | asphere |
| 4 | infinity | -0.013 | air | stop |
| 5 | 2.438 | 0.488 | 1.5264 / 56.000 | asphere |
| 6 | -1.255 | 0.286 | air | asphere |
| 7 | -0.467 | 0.267 | 1.6149 / 23.970 | asphere |
| 8 | -0.565 | 0.03 | air | asphere |
| 9 | 0.61 | 0.296 | 1.5264 / 56.000 | asphere |
| 10 | 0.734 | 0.569 | air | asphere |
| 11 | infinity | 0.3 | 1.51 / 64.167 | plane plate |
| 12 | infinity | 0.045 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.2894 | 4.554E-01 | -2.4186E-01 | 1.0748E+00 | -4.5161E+00 | 6.9923E+00 | -3.6134E+00 |
| 3 | -8.3994 | 6.3321E-01 | 8.0617E-01 | -3.0908E+00 | 2.1199E+01 | -8.1978E+01 | 1.1571E+02 |
| 5 | 19.519 | 4.0053E-01 | -6.2522E+00 | 4.6866E+01 | -3.1816E+02 | 1.0791E+03 | -1.5526E+03 |
| 6 | -0.26858 | -2.2477E-01 | -4.0891E-01 | -9.4895E+00 | 6.7333E+01 | -1.8672E+02 | 1.7504E+02 |
| 7 | -0.557 | 2.4706E+00 | -1.4495E+01 | 7.3612E+01 | -1.7195E+02 | 1.8086E+02 | -4.0306E+01 |
| 8 | -2.3678 | -5.0278E-01 | -1.0381E+00 | 9.1363E+00 | -1.6956E+01 | 8.6218E+00 | 7.2118E-01 |
| 9 | -4 | 7.2251E-01 | -4.0427E+00 | 2.1215E+01 | -6.6139E+01 | 1.046E+02 | -7.2057E+01 |
| 10 | -3.8422 | 6.5888E-02 | 4.1413E-01 | 3.214E+00 | -1.4959E+01 | 1.7413E+01 | -7.0507E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.137 | mm | 0.00682 | printed | lens table in text.md |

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
