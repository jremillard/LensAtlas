# Fisheye projection lens for a planetarium, 27 elements, 5.73 mm, f/3.2

- lens: US8270074B2/example-1
- source: US8270074B2
- example: Example 1, in text.md
- type: projection lens
- elements: 27
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.73
- f_number: 3.2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye projection lens for a planetarium by Konica Minolta from the patent "Magnified-projection
optical system and digital type planetarium device". It has 27 elements with spherical surfaces
only. The focal length is 5.73 mm at f/3.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 6250 from surface 1.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.336 | 6 | 1.5168 / 64.20 |  |
| 2 | 43.902 | 13.95 | air |  |
| 3 | 110.039 | 3.34 | 1.62041 / 60.34 |  |
| 4 | 26.322 | 14.45 | air |  |
| 5 | 363.038 | 2.6 | 1.65844 / 50.85 |  |
| 6 | 23.891 | 14.5 | air |  |
| 7 | -26.799 | 2.3 | 1.744 / 44.90 |  |
| 8 | -82.792 | 12.05 | air |  |
| 9 | -52.611 | 2.23 | 1.80518 / 25.46 |  |
| 10 | 457.099 | 1.6 | air |  |
| 11 | 554.594 | 10.8 | 1.60342 / 38.01 |  |
| 12 | -35.417 | 0.2 | air |  |
| 13 | 2085.784 | 6.15 | 1.60342 / 38.01 |  |
| 14 | -69 | 0.2 | air |  |
| 15 | 50.03 | 7.6 | 1.5168 / 64.20 |  |
| 16 | -498.56 | 31.3 | air |  |
| 17 | 13.444 | 2.3 | 1.7552 / 27.53 |  |
| 18 | 10.311 | 10.4 | air |  |
| 19 | infinity | 1.8 | air | stop |
| 20 | -141.634 | 1.86 | 1.744 / 44.90 |  |
| 21 | 16.011 | 2.83 | 1.5168 / 64.20 |  |
| 22 | -31.425 | 8.02 | air |  |
| 23 | 28.164 | 5 | 1.497 / 81.61 |  |
| 24 | -25.092 | 0.25 | air |  |
| 25 | -194.558 | 2.4 | 1.8061 / 40.73 |  |
| 26 | 20.703 | 2.6 | air |  |
| 27 | 38.207 | 4.9 | 1.497 / 81.61 |  |
| 28 | -32.563 | 0.4 | air |  |
| 29 | 39.116 | 5.5 | 1.497 / 81.61 |  |
| 30 | -43.053 | 19.25 | air |  |
| 31 | infinity | 91.51 | air |  |
| 32 | 90.371 | 10.5 | 1.497 / 81.61 |  |
| 33 | -77.948 | 3.5 | air |  |
| 34 | 76.255 | 7.8 | 1.497 / 81.61 |  |
| 35 | -186.743 | 5 | air |  |
| 36 | -58.6 | 5.2 | 1.7433 / 49.22 |  |
| 37 | 108.622 | 1.2 | air |  |
| 38 | 67.212 | 10.4 | 1.497 / 81.61 |  |
| 39 | -60.485 | 0.3 | air |  |
| 40 | 34.255 | 8.5 | 1.497 / 81.61 |  |
| 41 | 191.463 | 9.4 | air |  |
| 42 | -314.203 | 6.7 | 1.56883 / 56.04 |  |
| 43 | 18.876 | 7.58 | air |  |
| 44 | infinity | 7.58 | air |  |
| 45 | -18.876 | 6.7 | 1.56883 / 56.04 |  |
| 46 | 314.203 | 9.4 | air |  |
| 47 | -191.463 | 8.5 | 1.497 / 81.61 |  |
| 48 | -34.255 | 0.3 | air |  |
| 49 | 60.485 | 10.4 | 1.497 / 81.61 |  |
| 50 | -67.212 | 1.2 | air |  |
| 51 | -108.622 | 5.2 | 1.7433 / 49.22 |  |
| 52 | 58.6 | 5 | air |  |
| 53 | 186.743 | 7.8 | 1.497 / 81.61 |  |
| 54 | -76.255 | 3.5 | air |  |
| 55 | 77.948 | 10.5 | 1.497 / 81.61 |  |
| 56 | -90.37 | 12 | air |  |
| 57 | infinity | 60 | 1.5168 / 64.20 | plane plate |
| 58 | infinity | 40.01953 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.73 | mm | 0.0229 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the glass of surface 40 is printed as 1.497008 1.61, 1.49700 and 81.61 are
  meant.
- The patent prints 50.00 from the glass block to the display. The paraxial image lies 40.02 behind
  it, and only there is it sharp for all points of the field. So 40.02 is used here.
- The front lenses make an image of the display between the two parts, near the plane surface before
  surface 32.
- The table was read by an AI from the text of the patent and traced before it was taken.
