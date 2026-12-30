# Plastic lens of a passive rangefinder, 16 mm

- lens: US6215959B1/example-3-reception-lens
- source: US6215959B1
- example: Embodiment 3 in text.md, reception lens 17
- type: rangefinder lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- wavelength_um: 0.5876
- reading: AI

## Description

A rangefinder lens by Olympus Optical Co., Ltd. from the patent "Camera having autofocus function
independent of photographing optical system". It has one element and 1 aspheric surface. The focal
length is 16 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index for 20 degrees C. At 50 degrees C it is 1.4886, at -10 degrees C 1.4964.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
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
| f | focal length |  | 16 | mm | 0.3 | printed | Example 3-reception-lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 2 has lost its minus sign (41.621 in print). With it the
  focal length is 15.74 and the rays of an f/2 beam meet within 0.004 mm; as printed the focal
  length is 22.3 and the rays spread over 2 mm.
- The patent prints the focal length as "16 mm", a rounded number.
- Each of the two lenses of the rangefinder has a stop in front, 3 mm beside the axis of the lens.
  Its distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
