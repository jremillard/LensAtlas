# Wide-angle lens of a dual focal length single-use camera, 42 mm, f/14.25

- lens: US6101334A/table-1
- source: US6101334A
- example: Table 1 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.5098
- f_number: 14.25
- magnification: 0.00227542
- wavelength_um: 0.5876
- reading: AI

## Description

A plastic lens of Mobi Corporation for a cheap camera with two focal lengths, for sports events and
theaters. It takes the wide picture. The lens is fixed at a distance of 18 m.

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
| 1 | 6.83978409 | 2.5 | 1.49176 | element 1, acrylic |
| 2 | 9.04711519 | 36.618895 | air | to the film, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.839863 | 2.97237E-04 | 3.93371E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.5098 | mm | 0.15 | printed | Table 1, lens parameters |
| magnification | magnification | object at the printed distance | -0.002275 |  | 9.1e-06 | printed | Table 1, lens parameters |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers of the program for the mirrors and other empty planes (surfaces with the radius 0) are
  left out and their distances added up. The way to the film goes over up to four mirrors.
- The patent draws the camera with a shutter near the first lens but does not name the surface of
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
