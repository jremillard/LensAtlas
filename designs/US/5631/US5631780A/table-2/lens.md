# Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.44

- lens: US5631780A/table-2
- source: US5631780A
- example: Table 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 24.7008
- f_number: 1.44
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Nikon with a long back focus, for reflex cameras. The focal length is
24.7 mm at f/1.44, with a half field of 42 degrees. It has 10 elements and two aspheric surfaces.
Its two front lenses stay behind when the rest moves forward for near objects. The table gives the
settings for a distant object and for two near ones.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | F-number | half field (deg) | d4 | d19 |
|---|---|---|---|---|---|---|
| 1 | not given | infinity | 1.44 | 42 | 3.9552 | 38.0879 |
| 2 | -0.0336 | 716.8762 | 1.44 | 42 | 3.1049 | 38.9459 |
| 3 | -0.1296 | 174.8345 | 1.44 | 42 | 0.7174 | 41.4366 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.5712 | 2 | 1.77279 / 49.45 | element 1 |
| 2 | 25.1944 | 9 | air |  |
| 3 | 86.8911 | 4 | 1.80384 / 33.89 | element 2 |
| 4 | 489.8414 | d4 | air |  |
| 5 | 38.0686 | 1.7 | 1.6935 / 53.75 | element 3 |
| 6 | 18.3161 | 5.9 | air | asphere |
| 7 | 78.1429 | 14 | 1.5168 / 64.1 | element 4 |
| 8 | 65.7046 | 0.1 | air |  |
| 9 | 30.3334 | 9.2 | 1.84042 / 43.35 | element 5 |
| 10 | -54.0038 | 0.1 | air |  |
| 11 | -255.4688 | 1.5 | 1.4645 / 65.77 | element 6 |
| 12 | 38.7141 | 11.25 | air |  |
| 13 | -17.1388 | 1.5 | 1.86074 / 23.01 | element 7 |
| 14 | 85.9389 | 5 | 1.79631 / 40.9 | element 8 |
| 15 | -35.4691 | 0.1 | air | asphere |
| 16 | -643.3219 | 6.75 | 1.7481 / 52.3 | element 9 |
| 17 | -26.7136 | 0.05 | air |  |
| 18 | -57.3961 | 4.5 | 1.713 / 53.93 | element 10 |
| 19 | -29.1781 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.1127 | -7.1339E-06 | -6.908E-08 | 2.747E-10 | -1.3098E-12 |
| 15 | 2.0841 | 2.4916E-05 | 4.1989E-08 | -2.6002E-11 | 2.9292E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7008 | mm | 0.03 | printed | Table 2 in text.md |
| magnification_2 | magnification | position 2 | -0.0336 |  | 0.0003 | printed | Table 2 in text.md |
| magnification_3 | magnification | position 3 | -0.1296 |  | 0.0003 | printed | Table 2 in text.md |
| bf_1 | distance of the image from the last surface | position 1 | 38.0879 | mm | 0.01 | printed | Table 2 in text.md |
| bf_2 | distance of the image from the last surface | position 2 | 38.9459 | mm | 0.01 | printed | Table 2 in text.md |
| bf_3 | distance of the image from the last surface | position 3 | 41.4366 | mm | 0.01 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 2 and 3 are near settings, for objects at 716.9 and 174.8 mm in front of surface 1: the
  printed magnifications follow. The front group moves against the rest for focusing.
- The k of the patent is 1 + K: with K = k - 1 the light on the axis is sharp, with K = k it is not.
- The patent places the diaphragm in the wide space in the middle of the second group and prints no
  distance.
- The radius of surface 4 is printed as 89.8414. Used here: 489.8414; the first digit is lost. With
  it the focal length, the image distance and all near settings follow to 5 digits, also the printed
  ratio f1/f0 = 6.07. As printed the focal length is 22.5 mm.
- The terms C_8 and C_10 of surface 6 are printed as -0.27470 x 10^-9 and 0.13098 x 10^-11. Used
  here with the opposite signs, which are those of tables 3 to 5. Then the light on the axis is
  sharp to 0.07 mm; as printed the edge is 1 mm off.
- The table was read by an AI from the text of the patent and traced before it was taken.
