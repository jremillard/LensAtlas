# Projection lens for a television tube, 83.9 mm, F/1.07

- lens: US5148320A/table-a1
- source: US5148320A
- example: Table A1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 83.8785
- f_number: 1.07
- wavelength_um: 0.543
- reading: AI

## Description

A lens for projection television, by Mitsubishi. It throws the picture of a bright one-color tube on
a screen. Six groups: a weak front lens, an aspheric plastic lens, a negative lens against color
errors, the strong glass lens, a second aspheric plastic lens, and a negative lens that closes the
cooling liquid in front of the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 543 nm, the green light of the tube. The Abbe numbers are the usual ones of
  the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 878.31 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 226.677 | 6.682 | 1.591617 / 61.3 |  |
| 2 | 2045.943 | 0.249 | air |  |
| 3 | 84.498 | 6.724 | 1.494250 / 56.9 | asphere |
| 4 | 153.369 | 14.584 | air | asphere |
| 5 | 334.907 | 3.842 | 1.624421 / 36.3 |  |
| 6 | 110.254 | 8.205 | air |  |
| 7 | 80.508 | 27.774 | 1.591617 / 61.3 |  |
| 8 | -111.775 | 17.664 | air |  |
| 9 | -144.905 | 6.5 | 1.494250 / 56.9 | asphere |
| 10 | -73.094 | 26.889 | air | asphere |
| 11 | -41.819 | 4.5 | 1.624421 / 36.3 |  |
| 12 | -45.513 | 7.1 | 1.401958 | cooling liquid |
| 13 | infinity | 14.1 | 1.539800 | front plate of the tube |
| 14 | -350 | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.90945 | -3.04102E-07 | -3.17832E-10 | 2.73442E-13 | -6.7055E-17 |
| 4 | -2.1601 | 1.54008E-07 | -5.91317E-11 | 2.4833E-13 | -1.86228E-17 |
| 9 | 6.19867 | -3.06449E-08 | 4.97526E-10 | 1.87036E-13 | 1.46377E-16 |
| 10 | -2.62756 | 2.12633E-09 | 1.10451E-10 | 3.43109E-13 | 1.71775E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.8785 | mm | 1.01 | printed | Table A1 |
| magnification | magnification, image on the tube | object at the distance above | -0.106 |  | 0.001 | printed | Table A1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification.
- The focal length comes out 1 % longer than printed, reason unknown. The magnification at the
  printed value puts the image on the tube face within 0.6 mm, and the light of the full aperture
  meets within 0.1 mm of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
