# Projection lens with a very long back focus, 78.344 mm, F/4

- lens: US5795047A/table-3
- source: US5795047A
- example: Table 3, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 78.344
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

- Object at a distance of 3049.85 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.4 | 3 | 1.51825 / 64.1 |  |
| 2 | 77.215 | 10 | air |  |
| 3 | 947.809 | 3 | 1.59143 / 61.0 |  |
| 4 | 106.298 | 29.02 | air |  |
| 5 | 180.157 | 11 | 1.79191 / 25.7 |  |
| 6 | -160.423 | 2.87 | air |  |
| 7 | -201.45 | 2.5 | 1.59143 / 61.0 |  |
| 8 | 95.543 | 150.78 | air |  |
| 9 | -155.784 | 2 | 1.79191 / 25.7 |  |
| 10 | 1482.417 | 8.5 | 1.51825 / 64.1 |  |
| 11 | -129.924 | 0.4 | air |  |
| 12 | -454.418 | 6.7 | 1.51825 / 64.1 |  |
| 13 | -152.184 | 0.2 | air |  |
| 14 | 231.664 | 8.6 | 1.51825 / 64.1 |  |
| 15 | -253.481 | 237 | air |  |
| 16 | 114.813 | 12 | 1.49383 / 57.2 | asphere |
| 17 | infinity | 0.2 | 1.40000 / 51.9 |  |
| 18 | infinity | 2 | 1.51825 / 64.1 |  |
| 19 | infinity | 109 | 1.44150 / 63.1 | polarizing prism, with liquid |
| 20 | infinity | 2 | 1.51825 / 64.1 |  |
| 21 | infinity | 12 | air |  |
| 22 | infinity | 2.2 | 1.51825 / 64.1 | glass of the light valve |
| 23 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -7.24454 | 4.56346E-07 | -8.9055E-11 | 7.88822E-15 | -1.62184E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.344 | mm | 0.24 | printed | Table 3 |
| magnification | magnification, image on the light valve | object at the distance above | -0.0250063 |  | 0.0001 | printed | Table 3, printed as -39.99 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
