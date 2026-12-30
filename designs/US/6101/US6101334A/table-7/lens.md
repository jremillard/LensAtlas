# Lens of a dual focal length single-use camera, 49 mm, f/14.91

- lens: US6101334A/table-7
- source: US6101334A
- example: Table 7 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 48.6854
- f_number: 14.91
- magnification: 0.00266993
- wavelength_um: 0.5876
- reading: AI

## Description

A plastic lens of Mobi Corporation for a cheap camera with two focal lengths, for sports events and
theaters. It has a curved film to help a single lens. The lens is fixed at a distance of 18 m.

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
- Field: image heights up to 21.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.18536633 | 1.5 | 1.4917 | element 1, acrylic |
| 2 | 9.56016936 | 45.47038 | air | to the film, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K |
|---|---|
| 2 | -0.112372 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.6854 | mm | 0.15 | printed | Table 7, lens parameters |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind the lens is printed as "305238533" without its point and taken as 3.05238533; the
  place of the stop plane there does not change the image.
- The film is bent to a cylinder with a radius of about 200 mm, as the text says. The last thickness
  is the paraxial image; the printed length of 45.0824 mm puts the film 43.58 mm behind the lens,
  where the light from the edge of the opening meets.
- The numbers of the program for the mirrors and other empty planes (surfaces with the radius 0) are
  left out and their distances added up. The way to the film goes over up to four mirrors.
- The patent draws the camera with a shutter near the first lens but does not name the surface of
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
