# Telephoto lens of a dual focal length single-use camera, 140 mm, f/13.96

- lens: US6101334A/table-2
- source: US6101334A
- example: Table 2 in text.md
- type: telephoto lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 140.397
- f_number: 13.96
- magnification: 0.00772627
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
| 1 | 82.96647746 | 2.5 | 1.49175 | element 1, acrylic |
| 2 | 100.98642275 | 27.4 | air |  |
| 3 | 47.68758142 | 1.6 | 1.49175 | element 2, acrylic, asphere |
| 4 | 120.13184415 | 134.7 | air | to the film |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K |
|---|---|
| 3 | -3.22917 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.3967 | mm | 0.15 | printed | Table 2, lens parameters |
| magnification | magnification | object at the printed distance | -0.007726 |  | 3.0904e-05 | printed | Table 2, lens parameters |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the thickness of the second lens is printed as 0.6000000 and taken as 1.6. The
  printed length of 149.6 mm asks for it, and the focal length becomes 140.399 mm (printed 140.3967)
  instead of 140.996.
- The numbers of the program for the mirrors and other empty planes (surfaces with the radius 0) are
  left out and their distances added up. The way to the film goes over up to four mirrors.
- The patent draws the camera with a shutter near the first lens but does not name the surface of
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
