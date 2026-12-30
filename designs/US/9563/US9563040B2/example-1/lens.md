# Endoscope objective, 7 elements, 0.569 mm, f/5

- lens: US9563040B2/example-1
- source: US9563040B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.569
- f_number: 5
- half_field_deg: 76
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Wide-angle optical system and endoscope". It has
7 elements with 3 aspheric surfaces. The focal length is 0.569 mm at f/5, with a half field of 76
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4.878144 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.286885 | 1.883 / 40.8 |  |
| 2 | 0.82194 | 0.483607 | air |  |
| 3 | infinity | 0.475288 | 1.9591 / 17.4 |  |
| 4 | -2.70744 | 0.081967 | air |  |
| 5 | -7.77656 | 0.803279 | 1.5163 / 64.1 | asphere |
| 6 | 1.5336 | 0.327869 | air | asphere |
| 7 | infinity | 0.491803 | 1.816 / 46.6 | plane plate |
| 8 | infinity | 0.02459 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 12.29508 | 0.948401 | 1.816 / 46.6 |  |
| 11 | -4.56082 | 0.081967 | air |  |
| 12 | 2.62295 | 1.270492 | 1.7292 / 54.7 |  |
| 13 | -1.77686 | 0.327869 | 1.9591 / 17.4 |  |
| 14 | -4.72357 | 0.183674 | air |  |
| 15 | 4.2934 | 1.02459 | 1.8061 / 40.9 |  |
| 16 | -4.64897 | 0.491803 | air | asphere |
| 17 | infinity | 0.737705 | 1.5163 / 64.1 | plane plate |
| 18 | infinity | 0.57377 | 1.5163 / 64.1 | plane plate |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.81585E-01 | -1.7099E-01 | 2.92551E-02 | 3.50339E-02 |
| 6 | -0.484012 | 3.56447E-02 | 3.00682E-02 | -2.61528E-02 | 6.09574E-03 |
| 16 | 0 | 4.13814E-02 | 3.53986E-03 | 5.53823E-02 | -3.64465E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface, object at the printed distance |  | 0 | mm | 0.035 | printed | last line of the lens table of Example 1 in text.md |

## Printed but not compared

- Focal length 0.569 mm: see the notes.

## Notes

- The patent gives this system for looking forward (this table) and to the side through a reflecting
  prism in front of it. The front prism is described in the text only.
- The printed focal length of 0.569 mm does not follow from the table, which gives 0.591 mm. In the
  other examples the difference is 1 %. So one number of this table is probably a misprint, but it
  could not be found: several changes would fit equally well. As printed the lens is sharp at the
  printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
