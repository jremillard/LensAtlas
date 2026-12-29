# Telescope 1 m f/7.5 with two paraboloid mirrors, corrected for five wavelengths

- lens: US4743094A/table-5
- source: US4743094A
- example: Table V and Table II, in text.md
- type: telescope, mirrors and lenses
- elements: 6
- surfaces: sphere, conic, mirror
- materials: calcium fluoride, Hoya LAC7
- configurations: 1
- object: infinity
- focal_length_mm: 1000
- f_number: 7.5
- wavelength_um: 0.54607
- reading: AI

## Description

A telescope by Lockheed. Two paraboloid mirrors make a narrow parallel beam, 16 times smaller. A
lens group of calcium fluoride and lanthanum crown glass focuses it, and five wavelengths come to
the same focus. The lengths are for a focal length of 1000 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -400 | -187.5 | mirror |  |
| 2 | conic | -25 | 187.5 | mirror |  |
| 3 | sphere | infinity | 281.45 | air | hole in the primary mirror |
| 4 | sphere | 43.3125 | 1.5 | 1.435 / 95.06 |  |
| 5 | sphere | -48.1625 | 0.2437 | air |  |
| 6 | sphere | -46.3063 | 0.8312 | 1.65426 / 58.15 |  |
| 7 | sphere | -582.6437 | 64.0938 | air |  |
| 8 | sphere | 13.5438 | 1.3312 | 1.435 / 95.06 |  |
| 9 | sphere | -28.8875 | 0.2563 | air |  |
| 10 | sphere | -53.8 | 0.75 | 1.65426 / 58.15 |  |
| 11 | sphere | 57.025 | 13.125 | air |  |
| 12 | sphere | -6.4438 | 0.5 | 1.65426 / 58.15 |  |
| 13 | sphere | -7.7562 | 17.22479 | air |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1 |
| 2 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | Table V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table V has the small lens radii with only two or three digits, for example -0.0064 f, and gives a
  focal length of 1014.6 mm. Table II has the same lenses with more digits for the lens group alone.
  Here the mirrors are from Table V and the lenses from Table II times 0.625 (1000 mm divided by 16
  and by 100). Rounded, they are the numbers of Table V.
- The mirrors are paraboloids, so K is -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
