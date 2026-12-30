# Telephoto lens of a dual focal length single-use camera, 256 mm, f/25.48

- lens: US6101334A/table-5
- source: US6101334A
- example: Table 5 in text.md
- type: telephoto lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 256.2
- f_number: 25.48
- magnification: 0.0143513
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
| 1 | 63.03791292 | 2.5 | 1.49175 | element 1, acrylic, asphere |
| 2 | -59.0610373 | 26.42836767 | air |  |
| 3 | -1007.38993765 | 5.70621486 | 1.59048 | element 2, styrene, asphere |
| 4 | 25.42267785 | 134.7 | air | to the film |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K |
|---|---|
| 1 | -10.3319 |
| 3 | -192850 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 256.1995 | mm | 0.15 | printed | Table 5, lens parameters |
| magnification | magnification | object at the printed distance | -0.014357 |  | 5.7428e-05 | printed | Table 5, lens parameters |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers of the program for the mirrors and other empty planes (surfaces with the radius 0) are
  left out and their distances added up. The way to the film goes over up to four mirrors.
- The patent draws the camera with a shutter near the first lens but does not name the surface of
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
