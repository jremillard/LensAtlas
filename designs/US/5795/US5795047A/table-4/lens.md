# Projection lens with a very long back focus, 74.799 mm, F/4

- lens: US5795047A/table-4
- source: US5795047A
- example: Table 4, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 74.799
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

- Object at a distance of 2904.13 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.721 | 4 | 1.51825 / 64.1 |  |
| 2 | 75 | 12.04 | air |  |
| 3 | 480 | 4 | 1.59143 / 61.0 |  |
| 4 | 115.783 | 68.45 | air |  |
| 5 | 477.613 | 12 | 1.79191 / 25.7 |  |
| 6 | -96.4 | 3.5 | 1.59143 / 61.0 |  |
| 7 | 126.55 | 157.1 | air |  |
| 8 | -151.669 | 3 | 1.79191 / 25.7 |  |
| 9 | 1345.502 | 8.5 | 1.51825 / 64.1 |  |
| 10 | -140 | 0.34 | air |  |
| 11 | -1345.502 | 6.7 | 1.51825 / 64.1 |  |
| 12 | -177.817 | 0.2 | air |  |
| 13 | 249.379 | 7.4 | 1.51825 / 64.1 |  |
| 14 | -294.832 | 265 | air |  |
| 15 | 118.58 | 12 | 1.49383 / 57.2 | asphere |
| 16 | infinity | 125 | 1.44150 / 63.1 | polarizing prism, with liquid |
| 17 | infinity | 2 | 1.51825 / 64.1 |  |
| 18 | infinity | 12 | air |  |
| 19 | infinity | 1.1 | 1.51825 / 64.1 | glass of the light valve |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -5.46066 | 3.04901E-07 | -5.4046E-11 | 8.92473E-15 | -1.28088E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 74.799 | mm | 0.22 | printed | Table 4 |
| magnification | magnification, image on the light valve | object at the distance above | -0.0249688 |  | 0.0001 | printed | Table 4, printed as -40.05 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
