# Projection lens with a very long back focus, 77.94 mm, F/4

- lens: US5795047A/table-2
- source: US5795047A
- example: Table 2, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 77.94
- f_number: 4.0
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projector with three reflecting liquid crystal light valves, by Matsushita (Panasonic).
It needs more than four focal lengths of free space on the side of the light valves, for the mirrors
that join the colors and for a large polarizing prism filled with liquid. The light meets the light
valve at right angles over the whole field (telecentric). One plastic lens far behind the others is
aspheric. The table runs from the screen to the light valve.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not name the wavelength of the indices. The values fit the e line (546.1 nm), its
  standard wavelength; the Abbe numbers are those of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3043.69 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 549.654 | 3 | 1.51825 / 64.1 |  |
| 2 | 70.182 | 10 | air |  |
| 3 | infinity | 3 | 1.59143 / 61.0 |  |
| 4 | 112.813 | 20.87 | air |  |
| 5 | -212.365 | 2.5 | 1.59143 / 61.0 |  |
| 6 | 90.75 | 12 | 1.79191 / 25.7 |  |
| 7 | -454.393 | 129.06 | air |  |
| 8 | -183.541 | 2 | 1.79191 / 25.7 |  |
| 9 | 431.921 | 8.5 | 1.51825 / 64.1 |  |
| 10 | -130.503 | 0.34 | air |  |
| 11 | 1263.663 | 6.7 | 1.51825 / 64.1 |  |
| 12 | -188.283 | 0.2 | air |  |
| 13 | 159.64 | 7.4 | 1.51825 / 64.1 |  |
| 14 | -5902.96 | 237 | air |  |
| 15 | 108.262 | 12 | 1.49383 / 57.2 | asphere |
| 16 | infinity | 0.2 | 1.40000 / 51.9 |  |
| 17 | infinity | 2 | 1.51825 / 64.1 |  |
| 18 | infinity | 109 | 1.44150 / 63.1 | polarizing prism, with liquid |
| 19 | infinity | 2 | 1.51825 / 64.1 |  |
| 20 | infinity | 12 | air |  |
| 21 | infinity | 2.2 | 1.51825 / 64.1 | glass of the light valve |
| 22 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -12.8992 | 1.04258E-06 | -4.2778E-10 | 1.23588E-13 | -1.75548E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.94 | mm | 0.23 | printed | Table 2 |
| magnification | magnification, image on the light valve | object at the distance above | -0.0249938 |  | 0.0001 | printed | Table 2, printed as -40.01 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- The third group comes out 1 % weaker than its printed focal length (2.166 f), and the image lies
  2.8 mm behind the light valve. So one radius of that group is probably misprinted, perhaps surface
  9 (481.921 for 431.921 would fit). It could not be proven, so the numbers are kept as printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.8 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
