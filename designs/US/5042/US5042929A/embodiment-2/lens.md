# Projection lens for a liquid crystal light valve, 54.3 mm, F/2.4, second version

- lens: US5042929A/embodiment-2
- source: US5042929A
- example: second embodiment, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 54.3
- f_number: 2.4
- wavelength_um: 0.5461
- reading: AI

## Description

A wide-angle lens for projecting the picture of a liquid crystal panel (light valve) on a screen, by
Matsushita (Panasonic). A retrofocus front group leaves room for a folding mirror. A thin aspheric
plastic lens near the panel corrects distortion and lets the light meet the panel nearly at right
angles. The table runs from the screen to the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1009 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.598 | 8.44 | 1.69389 / 30.9 |  |
| 2 | 437.144 | 0.5 | air |  |
| 3 | 81.682 | 3.55 | 1.51815 / 64.1 |  |
| 4 | 23.44 | 34 | air |  |
| 5 | 46.816 | 14.1 | 1.69644 / 36.1 |  |
| 6 | -50.34 | 3.56 | air |  |
| 7 | -38.127 | 3.37 | 1.69389 / 56.9 |  |
| 8 | 52.944 | 5.67 | air |  |
| 9 | -93.148 | 6.5 | 1.62542 / 56.9 |  |
| 10 | -33.956 | 0.5 | air |  |
| 11 | 218.041 | 10.31 | 1.68066 / 55.5 |  |
| 12 | -86.691 | 49.5 | air |  |
| 13 | 478.206 | 9.84 | 1.49373 / 57.2 | asphere |
| 14 | 165.096 | 3.5 | air | asphere |
| 15 | infinity | 1.8 | 1.50 | front glass of the light valve |
| 16 | infinity | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 3.26392 | -9.32108E-07 | 2.14344E-10 | -2.66231E-13 | -8.12476E-17 |
| 14 | 11.3124 | -1.74325E-06 | -1.24408E-09 | -1.89063E-13 | 1.87837E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.3 | mm | 0.2 | printed | first embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has a flat mirror as surface 13 between the front group and the rear lens, only to fold
  the path. It is left out here, and its two distances (25.0 and 24.5) are added. So the surfaces
  after it have a number lower by one than in the patent.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, the panel. The patent speaks of a panel of 2.8 inches and a screen of 40 inches,
  which is close to this.
- The focal length, F-number and field angle are printed only once, before the first table. The
  calculated focal length of this lens is the same, so they are taken for both.
- The rear surface of the plastic lens has the same aspheric numbers as in the first embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
