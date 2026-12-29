# Projection lens for a television tube, 85.7 mm, F/1.05

- lens: US5148320A/table-b4
- source: US5148320A
- example: Table B4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.05
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Mitsubishi. It throws the picture of a bright one-color tube on
a screen. Six groups: a weak front lens, an aspheric plastic lens, a negative lens against color
errors, the strong glass lens, a second aspheric plastic lens, and a negative lens that closes the
cooling liquid in front of the tube. The table runs from the screen to the tube. The four lenses B1
to B4 are for different distances of the screen; only the glass lenses differ.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1046.94 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 81.6.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160 | 6.61 | 1.58913 / 61.0 |  |
| 2 | 247.6416 | 0.22 | air |  |
| 3 | 77.35043 | 6.63 | 1.49197 / 55.5 | asphere |
| 4 | 137.85712 | 15.2 | air | asphere |
| 5 | 200 | 3.8 | 1.62004 / 36.0 |  |
| 6 | 98.23767 | 5.27 | air |  |
| 7 | 75.00398 | 13.86 | 1.58913 / 61.0 |  |
| 8 | -2262.5386 | 3.5 | air |  |
| 9 | 1636.06476 | 9.9 | 1.51680 / 64.3 |  |
| 10 | -109.13813 | 15.25 | air |  |
| 11 | -111.94447 | 6.53 | 1.49197 / 55.5 | asphere |
| 12 | -67.33752 | 27.18 | air | asphere |
| 13 | -40.6764 | 4.5 | 1.62004 / 36.0 |  |
| 14 | -44.71298 | 7.1 | 1.42500 / 73.2 | cooling liquid |
| 15 | infinity | 14.1 | 1.53738 / 56.6 | front plate of the tube |
| 16 | -350 | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.559922 | -2.23052E-07 | -2.78479E-10 | 2.41274E-13 | -7.3914E-17 |
| 4 | 0.628784 | 2.7176E-07 | -6.81491E-11 | 2.63547E-13 | -3.51497E-17 |
| 11 | 5.125409 | 1.73316E-07 | 8.91542E-10 | 2.62521E-13 | 6.68171E-17 |
| 12 | -2.94098 | -1.35126E-07 | 1.43807E-10 | 7.21082E-13 | -2.2307E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 1 | printed | the table ends at the face of the tube |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length for this table.
- Entrance pupil: the calculated focal length (85.68 mm) divided by the printed F-number.
- The printed distance of the screen puts the paraxial image within 1 mm of the tube face, and the
  light of the full aperture within 0.5 mm, which confirms the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
