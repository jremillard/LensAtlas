# Telephoto lens of a dual focal length single-use camera, 167 mm, f/16.37

- lens: US6101334A/table-3
- source: US6101334A
- example: Table 3 in text.md
- type: telephoto lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 166.6
- f_number: 16.37
- magnification: 0.00919528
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
| 1 | 56.71365418 | 2.5 | 1.49175 | element 1, acrylic |
| 2 | 191.86832977 | 27.4 | air |  |
| 3 | 71.59299716 | 1.6 | 1.49175 | element 2, acrylic, asphere |
| 4 | 68.73995511 | 134.7 | air | to the film |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K |
|---|---|
| 3 | -3.11933 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 166.6001 | mm | 0.15 | printed | Table 3, lens parameters |
| magnification | magnification | object at the printed distance | -0.009195 |  | 3.678e-05 | printed | Table 3, lens parameters |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers of the program for the mirrors and other empty planes (surfaces with the radius 0) are
  left out and their distances added up. The way to the film goes over up to four mirrors.
- The patent draws the camera with a shutter near the first lens but does not name the surface of
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
