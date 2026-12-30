# Autofocus receiving lens of a camera, 1 element, 16 mm

- lens: US5815747A/reception-lens-17
- source: US5815747A
- example: Paragraphs 50 to 58 in text.md
- type: single lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- wavelength_um: 0.5876
- reading: AI

## Description

A plastic lens by Olympus that belongs to the autofocus of a compact camera. It images a spot of
light on the subject onto a sensor. Because it is plastic, warmth shifts the spot, and the camera
uses that to correct the focus of the picture-taking lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use f/3 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0958 | 5.7 | 1.4924 | element 1, asphere |
| 2 | -41.621 | 12.48816 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1.1714 | 6.6219E-05 | -2.6529E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.3 | printed | paragraph 50 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the second radius is -41.621, the patent text has 41.621. A minus sign is
  lost: with it the focal length is 15.74 mm (printed: 16 mm) and real rays meet within 0.002 mm;
  without it the focal length is 22.3 mm.
- The index is for 20 °C. The patent also prints 1.4886 for 50 °C and 1.4964 for -10 °C.
- The aperture in front of the lens is 3 mm off the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
