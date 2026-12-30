# Infrared lens, 4 elements, 2.83 mm, f/2

- lens: US10209495B2/embodiment-6
- source: US10209495B2
- example: Embodiment 6, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.83
- f_number: 2
- half_field_deg: 39
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.83 mm at f/2, with a half
field of 39 degrees.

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
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.121 | air |  |
| 2 | infinity | -0.121 | air | stop |
| 3 | 1.696 | 0.456 | 1.6235 / 21.5 | asphere |
| 4 | 7.959 | 0.507 | air | asphere |
| 5 | -2.048 | 0.312 | 1.6235 / 21.5 | asphere |
| 6 | -2.024 | 0.209 | air | asphere |
| 7 | -1.24 | 0.537 | 1.6235 / 21.5 | asphere |
| 8 | -1.757 | 0.112 | air | asphere |
| 9 | 0.965 | 0.578 | 1.6235 / 21.5 | asphere |
| 10 | 0.989 | 0.703 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.365 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -7.0191 | 1.5332E-01 | -1.8249E-01 | 1.0711E-01 | -2.0703E-01 | 1.7302E-01 | -2.3955E-01 |
| 4 | -155.65 | -4.1795E-02 | -1.7196E-01 | 7.975E-02 | -4.748E-01 | 8.3547E-01 | -5.445E-01 |
| 5 | 1.483 | -3.8858E-02 | -7.3173E-01 | 9.157E-01 | -2.3758E-01 | 1.0634E+00 | -1.0539E+00 |
| 6 | -0.13136 | 6.2002E-01 | -1.8227E+00 | 2.1553E+00 | -1.3229E+00 | 8.7879E-01 | -3.623E-01 |
| 7 | -12.853 | 6.6162E-01 | -1.5202E+00 | 1.8806E+00 | -1.9691E+00 | 1.4179E+00 | -4.3701E-01 |
| 8 | -19.603 | -1.6757E-01 | 2.9851E-01 | -3.2589E-01 | 8.0249E-02 | 5.6261E-02 | -2.4346E-02 |
| 9 | -0.97252 | -3.6933E-01 | 1.9276E-01 | -1.0443E-01 | 4.1127E-02 | -8.549E-03 | 6.82E-04 |
| 10 | -0.83679 | -3.304E-01 | 1.2796E-01 | -4.2692E-02 | 8.58E-03 | -8.41E-04 | 1.7E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.01698 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.65), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6235 in place of 1.65.
  The plastics with these numbers have about such indices near 0.94 µm. The lens is written with
  these calculated indices; the index of the filter plate is the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
