# Fisheye lens, 7 elements, 1.1448 mm, f/2.5544

- lens: US9874718B2/embodiment-2
- source: US9874718B2
- example: Embodiment 2, in text.md
- type: fisheye lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.1448
- f_number: 2.5544
- half_field_deg: 93.5
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Hanwha Techwin from the patent "Wide angle lens system". It has 7 elements with 3
aspheric surfaces. The focal length is 1.1448 mm at f/2.5544, with a half field of 93.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 93.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.29342 | 0.7 | 1.910822 / 35.2500 |  |
| 2 | 7.6 | 2.1 | air |  |
| 3 | 17 | 0.7 | 1.772501 / 49.4670 | asphere |
| 4 | 5 | 3.040909 | air |  |
| 5 | -168.94715 | 1.1 | 1.8042 / 46.5025 |  |
| 6 | 3.84484 | 3.717698 | air |  |
| 7 | 22.97195 | 1.2 | 2.00272 / 19.3170 |  |
| 8 | -12.5005 | 1.47195 | air |  |
| 9 | infinity | 2.056601 | air | stop |
| 10 | 7.61 | 1.402379 | 1.496997 / 81.6084 |  |
| 11 | -3.4 | 0.7 | 1.945945 / 17.9843 |  |
| 12 | -37.35559 | 0.2 | air |  |
| 13 | 11.87454 | 1.610462 | 1.772501 / 49.4670 | asphere |
| 14 | -3.83144 | 0.837693 | air | asphere |
| 15 | infinity | 1 | 1.516798 / 64.1983 | plane plate |
| 16 | infinity | 3.162309 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.417532E-04 | -1.372213E-05 | 1.911865E-07 | 0 |
| 13 | 0 | -2.560645E-03 | -1.852394E-05 | 3.377011E-05 | -7.128291E-07 |
| 14 | 0 | 3.313307E-03 | -1.18165E-04 | 1.337748E-05 | 2.568224E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.1448 | mm | 0.01145 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length calculated from the table is 0.9 % shorter than the printed one, and the image
  lies 0.04 mm before the printed place. The picture is sharp; no misprint was found.
- The table was read by an AI from the text of the patent and traced before it was taken.
