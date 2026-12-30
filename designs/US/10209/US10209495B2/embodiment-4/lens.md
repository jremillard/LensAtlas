# Infrared lens, 4 elements, 2.855 mm, f/2

- lens: US10209495B2/embodiment-4
- source: US10209495B2
- example: Embodiment 4, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.855
- f_number: 2
- half_field_deg: 39
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens by Newmax Technology from the patent "Four-piece infrared single wavelength lens
system". It has 4 elements with 8 aspheric surfaces. The focal length is 2.855 mm at f/2, with a
half field of 39 degrees.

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
| 3 | 1.696 | 0.462 | 1.633 / 20.4 | asphere |
| 4 | 7.599 | 0.512 | air | asphere |
| 5 | -2.1 | 0.313 | 1.633 / 20.4 | asphere |
| 6 | -2.103 | 0.201 | air | asphere |
| 7 | -1.212 | 0.515 | 1.633 / 20.4 | asphere |
| 8 | -1.728 | 0.117 | air | asphere |
| 9 | 0.972 | 0.572 | 1.633 / 20.4 | asphere |
| 10 | 1.011 | 0.704 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 0.365 | air |  |

Materials are index / Abbe number: the index near 0.94 µm (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -6.8246 | 1.5482E-01 | -1.8487E-01 | 1.0262E-01 | -1.9769E-01 | 2.1613E-01 | -2.9139E-01 |
| 4 | -170.55 | -3.9271E-02 | -1.5927E-01 | 9.9281E-02 | -4.8807E-01 | 6.2845E-01 | -3.0062E-01 |
| 5 | 1.6461 | -4.3192E-02 | -7.1753E-01 | 9.5669E-01 | -2.6996E-01 | 9.0112E-01 | -9.0112E-01 |
| 6 | -0.61148 | 6.2907E-01 | -1.8318E+00 | 2.1348E+00 | -1.3225E+00 | 9.0233E-01 | -3.6907E-01 |
| 7 | -13.664 | 6.6619E-01 | -1.5174E+00 | 1.8743E+00 | -1.9775E+00 | 1.4197E+00 | -4.3269E-01 |
| 8 | -19.942 | -1.5415E-01 | 2.8817E-01 | -3.2499E-01 | 8.2781E-02 | 5.6011E-02 | -2.5032E-02 |
| 9 | -0.94687 | -3.6471E-01 | 1.9169E-01 | -1.0469E-01 | 4.1125E-02 | -8.531E-03 | 6.82E-04 |
| 10 | -0.80878 | -3.223E-01 | 1.2387E-01 | -4.2475E-02 | 8.668E-03 | -8.4E-04 | 1.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.855 | mm | 0.01713 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this an infrared lens for a single wavelength but does not name the wavelength.
  The table prints indices at the d line (1.661), but the printed focal lengths of the single lenses
  and of the whole lens do not fit these. Over all embodiments they ask for 1.6330 in place of
  1.661. The plastics with these numbers have about such indices near 0.94 µm. The lens is written
  with these calculated indices; the index of the filter plate is the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
