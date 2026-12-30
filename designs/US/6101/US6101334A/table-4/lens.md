# Telephoto lens of a dual focal length single-use camera, 205 mm, f/19.54

- lens: US6101334A/table-4
- source: US6101334A
- example: Table 4 in text.md
- type: telephoto lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 204.665
- f_number: 19.54
- magnification: 0.0113717
- wavelength_um: 0.5876
- reading: AI

## Description

A plastic lens of Mobi Corporation for a cheap camera with two focal lengths, for sports events and
theaters. It takes the enlarged picture, as if seen through binoculars; mirrors fold the long way to
the film around the camera. The lens is fixed at a distance of 18 m.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say to which wavelength the indexes belong.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 18288 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.34608728 | 2.5 | 1.49175 | element 1, acrylic |
| 2 | -89.34608728 | 30.342234 | air |  |
| 3 | 446.04631417 | 1.6 | 1.59048 | element 2, styrene, asphere |
| 4 | 62.25899234 | 134.7 | air | to the film |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K |
|---|---|
| 3 | 117.506 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 204.6647 | mm | 0.41 | printed | Table 4, lens parameters |
| magnification | magnification | object at the printed distance | -0.011351 |  | 4.5404e-05 | printed | Table 4, lens parameters |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind the first lens is printed as 2.5 mm and 4.94223396 mm. The
  first number is a copy of the line above; the printed length of 152.5422 mm leaves no room for it.
- The focal length is 205.03 mm (printed 204.6647), 0.18 percent too long. A digit in the radii
  101.34608728 or 89.34608728, which end in the same figures, may be wrong; no single one explains
  the rest.
- The numbers of the program for the mirrors and other empty planes (surfaces with the radius 0) are
  left out and their distances added up. The way to the film goes over up to four mirrors.
- The patent draws the camera with a shutter near the first lens but does not name the surface of
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
