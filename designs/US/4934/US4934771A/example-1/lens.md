# Infrared lens with strong barrel distortion, 102 mm, f/2.7

- lens: US4934771A/example-1
- source: US4934771A
- example: Example I, in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 102
- f_number: 2.7
- half_field_deg: 4.4
- wavelength_um: 10
- reading: AI

## Description

A lens of five germanium elements for 8 to 12 µm, by Pilkington. It bends the picture on purpose:
the middle is shown larger than the edge, so more points of a small detector fall on the middle. An
eyepiece with the opposite bend makes the picture straight again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The number e of the patent is 1 + K here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.4 degrees.
- Image plane: at the printed distance, the last thickness. It is negative.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.23 | 4.068 | 4.003 | asphere |
| 2 | 128.487 | 52.2 | air |  |
| 3 | 249.115 | 2.034 | 4.003 |  |
| 4 | 48.027 | 30.368 | air |  |
| 5 | 116.812 | 3.543 | 4.003 | asphere |
| 6 | 578.351 | 19.447 | air |  |
| 7 | 137.129 | 3.27 | 4.003 | asphere |
| 8 | 11710.466 | 18.266 | air |  |
| 9 | -14.77 | -0.951 | 4.003 | asphere |
| 10 | 35.674 | -0.433 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.069 | 3.87E-08 | -5.1E-11 |
| 5 | 17.584 | 7.44E-08 | -2.52E-11 |
| 7 | -528.22 | 1.56E-08 | -1.35E-11 |
| 9 | -53.168 | 1.85E-08 | -3.66E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102 | mm | 0.408 | printed | Example I, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last lens has a negative thickness and the image lies before its back. The patent says so
  itself: it is a theoretical design that would need more work.
- The power of ten of a and b is missing in the text. The ray trace proves a as 1E-7 r^4 and b as
  1E-10 r^6: with them the path difference at F/2.7 is 0.04 wavelengths, with other powers it is at
  least 0.07 and mostly much more.
- Example II (visible light, 45 mm) is left out: the powers of ten are missing there too, and the
  trace does not settle them.
- The table was read by an AI from the text of the patent and traced before it was taken.
