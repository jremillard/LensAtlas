# Endoscope objective, 7 elements, 0.566 mm, f/5

- lens: US9563040B2/example-2
- source: US9563040B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.566
- f_number: 5
- half_field_deg: 74
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Wide-angle optical system and endoscope". It has
7 elements with 3 aspheric surfaces. The focal length is 0.566 mm at f/5, with a half field of 74
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4.066102 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.286885 | 1.883 / 40.8 |  |
| 2 | 0.79205 | 0.467213 | air |  |
| 3 | infinity | 0.468048 | 1.9343 / 18.9 |  |
| 4 | -2.84888 | 0.081967 | air |  |
| 5 | -21.31148 | 0.870556 | 1.5163 / 64.1 | asphere |
| 6 | 1.12433 | 0.567778 | air | asphere |
| 7 | infinity | 0.491803 | 1.5163 / 64.1 | plane plate |
| 8 | infinity | 0.02459 | air |  |
| 9 | infinity | 0.087009 | air | stop |
| 10 | 12.29508 | 0.948401 | 1.816 / 46.6 |  |
| 11 | -4.49367 | 0.170697 | air |  |
| 12 | 2.32825 | 1.270492 | 1.7292 / 54.7 |  |
| 13 | -2.73661 | 0.327869 | 1.9343 / 18.9 |  |
| 14 | -28.22847 | 0.233287 | air |  |
| 15 | infinity | 0.327869 | 1.5163 / 64.1 | plane plate |
| 16 | infinity | 0.118685 | air |  |
| 17 | 2.87047 | 1.147541 | 1.5163 / 64.1 |  |
| 18 | -2.86885 | 0.532787 | air | asphere |
| 19 | infinity | 0.737705 | 1.5163 / 64.1 | plane plate |
| 20 | infinity | 0.57377 | 1.5163 / 64.1 | plane plate |
| 21 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.7775E-02 | 5.14143E-02 | -1.46876E-01 | 9.66753E-02 |
| 6 | -10.486544 | 1.81585E-01 | -9.61834E-02 | 2.49683E-02 | -2.57298E-03 |
| 18 | 0 | 1.7781E-01 | -1.37418E-01 | 1.37236E-01 | -1.90231E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.566 | mm | 0.00679 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this system for looking forward (this table) and to the side through a reflecting
  prism in front of it. The front prism is described in the text only.
- The printed focal length is about 1 % shorter than that of the table. The patent calculated it at
  the e line: with the e-line indices of the same glasses it follows within 0.2 %. The index 1.9343
  of the glass with the Abbe number 18.9 is already the e-line one.
- The table was read by an AI from the text of the patent and traced before it was taken.
