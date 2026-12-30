# Infrared lens, 3 elements, 1.264 mm, f/1.4

- lens: US10007096B2/embodiment-2
- source: US10007096B2
- example: Embodiment 2, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.264
- f_number: 1.4
- half_field_deg: 27.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Three-piece infrared single wavelength lens
system". It has 3 elements with 6 aspheric surfaces. The focal length is 1.264 mm at f/1.4, with a
half field of 27.5 degrees.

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
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.003 | air |  |
| 2 | infinity | -0.003 | air | stop |
| 3 | 0.956 | 0.479 | 1.535 / 56.000 | asphere |
| 4 | -56.134 | 0.258 | air | asphere |
| 5 | -0.453 | 0.221 | 1.6272 / 21.500 | asphere |
| 6 | -0.499 | 0.03 | air | asphere |
| 7 | 0.669 | 0.274 | 1.6272 / 21.500 | asphere |
| 8 | 0.752 | 0.367 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.167 | plane plate |
| 10 | infinity | 0.144 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.14591 | -1.4983E-01 | 1.4038E+00 | -2.9628E+01 | 2.2943E+02 | -8.0646E+02 | 1.0122E+03 |
| 4 | 8645.3 | -2.5141E-01 | 4.8007E+00 | -6.9229E+01 | 4.5491E+02 | -1.3541E+03 | 1.433E+03 |
| 5 | -0.50418 | 2.165E+00 | -3.7831E+00 | -3.4353E+01 | 4.9418E+02 | -1.67E+03 | 1.8433E+03 |
| 6 | -1.4998 | -3.2878E-01 | 3.5347E+00 | -3.0133E+01 | 1.4609E+02 | -2.612E+02 | 1.4485E+02 |
| 7 | -10.282 | 1.8526E+00 | -1.3143E+01 | 5.8273E+01 | -1.6768E+02 | 2.6112E+02 | -1.7938E+02 |
| 8 | -5.4983 | -8.368E-02 | 1.1134E+00 | -6.4602E+00 | 1.3145E+01 | -2.0481E+01 | 1.5542E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.264 | mm | 0.00758 | printed | lens table in text.md |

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
