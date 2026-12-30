# Endoscope objective, 7 elements, 0.588 mm, f/3

- lens: US9563040B2/example-6
- source: US9563040B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.588
- f_number: 3
- half_field_deg: 73.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Wide-angle optical system and endoscope". It has
7 elements with 3 aspheric surfaces. The focal length is 0.588 mm at f/3, with a half field of 73.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 19.917502 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 73.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.416667 | 1.7682 / 71.8 |  |
| 2 | 1.12833 | 0.716667 | air |  |
| 3 | -3.66667 | 0.458333 | 1.9343 / 18.9 |  |
| 4 | -3.13864 | 0.083333 | air |  |
| 5 | -6.14499 | 1.5 | 1.5163 / 64.1 | asphere |
| 6 | 2.88252 | 1.143789 | air | asphere |
| 7 | infinity | 0.666667 | 1.5163 / 64.1 | plane plate |
| 8 | infinity | 0.05 | air |  |
| 9 | infinity | 0.166667 | air | stop |
| 10 | 10.5 | 1.133333 | 1.816 / 46.6 |  |
| 11 | -6.47879 | 0.166667 | air |  |
| 12 | 3.75 | 1.681428 | 1.816 / 46.6 |  |
| 13 | -3.22553 | 0.416667 | 1.9343 / 18.9 |  |
| 14 | 22.71414 | 0.166667 | air |  |
| 15 | 3.33333 | 1.35 | 1.5163 / 64.1 |  |
| 16 | -3.14155 | 0.583333 | air | asphere |
| 17 | infinity | 0.833333 | 1.5163 / 64.1 | plane plate |
| 18 | infinity | 0.833333 | 1.5163 / 64.1 | plane plate |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 4.88513E-02 | -2.32544E-02 | 3.96655E-03 | 1.34335E-04 |
| 6 | 0 | 2.10465E-03 | -5.18526E-03 | 8.48642E-04 | -6.04811E-05 |
| 16 | 0 | 4.28587E-02 | 3.08236E-02 | -2.79936E-02 | 8.68532E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.588 | mm | 0.00706 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this system for looking forward (this table) and to the side through a reflecting
  prism in front of it. The front prism is described in the text only.
- The printed focal length is about 1 % shorter than that of the table. The patent calculated it at
  the e line: with the e-line indices of the same glasses it follows within 0.2 %. The index 1.9343
  of the glass with the Abbe number 18.9 is already the e-line one.
- The text gives the third set of aspheric terms for the "Eighteenth Surface". This is a misprint
  for surface 16: the table marks surface 16 as aspheric, and surface 18 is a plane plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
