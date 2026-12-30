# Infrared lens, 3 elements, 100 mm, f/0.7

- lens: US6507432B1/example-3
- source: US6507432B1
- example: Example 3 in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.7
- wavelength_um: 10.0
- reading: AI

## Description

An infrared lens by Fuji Photo Optical Co., Ltd. from the patent "Bright wide-angle infrared lens".
It has 3 elements and 2 aspheric surfaces. The focal length is 100 mm at f/0.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 10 micrometers (germanium).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.864 | 25.27 | 4.00318 | element 1 |
| 2 | 171.26 | 8.29 | air | asphere |
| 3 | 118.72 | 11.77 | 4.00318 | element 2 |
| 4 | 57.335 | 62.18 | air |  |
| 5 | 85.396 | 15.3 | 4.00318 | element 3, asphere |
| 6 | 156.24 | 21.7 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.1451 | 9.2978E-08 | -3.8623E-12 | 3.7479E-16 | -7.0113E-21 |
| 5 | -0.0641 | 7.4164E-08 | -1.5056E-11 | -7.6647E-16 | -2.1977E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3 in text.md |
| f12 | focal length of surfaces 1 to 4 |  | 215.8 | mm | 0.3 | printed | Table 4 in text.md |
| f3 | focal length of surfaces 5 and 6 |  | 54 | mm | 0.1 | printed | Table 4 in text.md |
| image_distance | distance from the last surface to the image |  | 21.7 | mm | 0.03 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls K the eccentricity. Real rays show that it is 1 + K, as in examples 1 and 2:
  light on the axis is then sharp within 0.05 mm, with the printed number as K it is spread over 4
  mm.
- F-number and field: the text gives F/0.65 to 0.70 and full angles of 17.8 to 20.8 degrees for all
  three examples.
- The image distance is printed as the last thickness, 21.70 mm; the paraxial focus is at 21.712 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
