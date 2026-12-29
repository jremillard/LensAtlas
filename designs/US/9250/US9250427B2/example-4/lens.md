# Zoom lens, 17 elements, 10 to 12.94 mm, f/1.9 to 2.1

- lens: US9250427B2/example-4
- source: US9250427B2
- example: Example 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 10 to 12.94
- f_number: 1.9 to 2.1
- half_field_deg: 44.8 to 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection lens and projection display
apparatus". It has 17 elements and 3 aspheric surfaces. The focal length is 10 to 12.94 mm at f/1.9
to 2.1, with a half field of 44.8 to 37.7 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d6 | d8 | d10 | d14 | d17 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.9 | 44.8 | infinity | 9.9399 | 5.8172 | 14.0399 | 18.7526 | 10.0382 | 1.5583 | -0.000201 |
| 2 | 13 | 2.1 | 37.6 | infinity | 9.9399 | 5.8172 | 3.9434 | 26.5845 | 1.7247 | 12.1364 | 0.000341 |
| 3 | 9.98 | 1.9 | 44.8 | 1300 | 9.3207 | 7.5221 | 13.05 | 18.7526 | 10.0382 | 1.5583 | -0.000209 |
| 4 | 12.98 | 2.1 | 37.6 | 1300 | 9.3207 | 7.5221 | 2.9534 | 26.5845 | 1.7247 | 12.1364 | 0.000384 |
| 5 | 9.94 | 1.9 | 44.9 | 480 | 8.2502 | 10.3468 | 11.4503 | 18.7526 | 10.0382 | 1.5583 | -0.000212 |
| 6 | 12.94 | 2.1 | 37.7 | 480 | 8.2502 | 10.3468 | 1.3537 | 26.5845 | 1.7247 | 12.1364 | 0.000379 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.5959 | 5.2952 | 1.491 / 57.58 | element 1, asphere |
| 2 | -66.3992 | 9.8642 | air | asphere |
| 3 | 106.1713 | 2.0424 | 1.63854 / 55.38 | element 2 |
| 4 | 20.3398 | 11.9747 | air |  |
| 5 | -35.9336 | 1.5886 | 1.801 / 34.97 | element 3 |
| 6 | 52.1752 | d6 | air |  |
| 7 | -185.9193 | 2.9653 | 1.63854 / 55.38 | element 4 |
| 8 | -66.1914 | d8 | air |  |
| 9 | -37.7348 | 3.4948 | 1.51633 / 64.14 | element 5 |
| 10 | -30.2399 | d10 | air |  |
| 11 | 202.4502 | 4.8338 | 1.7725 / 49.6 | element 6 |
| 12 | -106.174 | 1.7474 | air |  |
| 13 | 36.9946 | 6.0517 | 1.744 / 44.78 | element 7 |
| 14 | 197.7695 | d14 | air |  |
| 15 | -246.7645 | 0.991 | 1.7725 / 49.6 | element 8 |
| 16 | 20.0666 | 3.0258 | 1.51633 / 64.14 | element 9 |
| 17 | infinity | d17 | air |  |
| 18 | 85.6462 | 0.3026 | 1.52516 / 53.74 | element 10, asphere |
| 19 | 85.6462 | 1.7399 | 1.58144 / 40.75 | element 11 |
| 20 | 36.8979 | 1.0515 | air |  |
| 21 | 57.7944 | 6.4829 | 1.48749 / 70.23 | element 12 |
| 22 | -11.3438 | 1.1347 | 1.834 / 37.16 | element 13 |
| 23 | -80.3335 | 1.0969 | air |  |
| 24 | 262.1529 | 1.2936 | 1.804 / 46.58 | element 14 |
| 25 | 33.6193 | 5.6961 | 1.497 / 81.54 | element 15 |
| 26 | -33.6193 | 0.6657 | air |  |
| 27 | 235.7943 | 4.8338 | 1.497 / 81.54 | element 16 |
| 28 | -29.9424 | d28 | air |  |
| 29 | 50.962 | 4.8262 | 1.63854 / 55.38 | element 17 |
| 30 | -76.4314 | 10.2848 | air |  |
| 31 | infinity | 24.4336 | 1.51633 / 64.14 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.9949739502 | 1.6223167E-04 | 5.0427551E-05 | -2.0244753E-06 | 1.1839469E-08 | 9.5645446E-10 | -1.4248257E-11 | -2.3271572E-13 |
| 2 | -11.158003 | 2.1340792E-04 | 3.1117648E-05 | -1.0654979E-06 | 1.9290265E-09 | 1.5689719E-10 | -2.4539367E-12 | 1.5016888E-13 |
| 18 | 0 | 0 | 1.915462E-05 | 0 | 6.5379339E-08 | 0 | 9.2570058E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|
| 1 | 2.9286313E-15 | 9.6045213E-17 | -1.1021685E-18 | 6.7907082E-23 | -8.7632331E-24 | -1.2647281E-25 |
| 2 | 9.2411215E-17 | -9.3750631E-17 | 7.1920937E-19 | -2.7553411E-22 | -2.9342221E-24 | 1.4346455E-24 |
| 18 | 2.0138938E-12 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 13 | mm | 0.052 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 9.98 | mm | 0.0399 | printed | TABLE-US-00011 or the text next to it |
| f_4 | focal length | position 4 | 12.98 | mm | 0.0519 | printed | TABLE-US-00011 or the text next to it |
| f_5 | focal length | position 5 | 9.94 | mm | 0.0398 | printed | TABLE-US-00011 or the text next to it |
| f_6 | focal length | position 6 | 12.94 | mm | 0.0518 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, distance
  to the image, object distance.
- Positions 1-2 are for projection distance infinity, 3-4 for 1300 and 5-6 for 480 (projection
  distance taken from surface 1, in the units normalized to f = 10).
