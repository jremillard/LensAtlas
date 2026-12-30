# Optical disc lens, 3 elements, 7.6048 mm

- lens: US3936154A/embodiment-2
- source: US3936154A
- example: Figure 3 in text.md
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.6048
- wavelength_um: 0.6328
- reading: AI

## Description

An optical disc lens by Bell & Howell Company from the patent "Short focal length large aperture
optical system". It has 3 elements and 2 aspheric surfaces. The focal length is 7.6048 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm, as printed, and the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives all lengths in inches. They are multiplied by 25.4 here.

## System

- Object at a distance of 146.3 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.45. This is on the side of the image.
- Half field: 2.58 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.37464 | 1.89738 | 1.4898 / 57.4 | element 1 |
| 2 | -6.27888 | 16.26108 | air |  |
| 3 | 13.758418 | 3.15214 | 1.4898 / 57.4 | element 2, asphere |
| 4 | -29.54528 | 0.63246 | air |  |
| 5 | 5.972048 | 6.55066 | 1.4898 / 57.4 | element 3, asphere |
| 6 | 17.36852 | 3.67839 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.936394E-05 | -3.001336E-07 | -1.000256E-09 | -1.059663E-10 | -2.80789E-13 | -7.332009E-16 | -6.233333E-19 | 6.107049E-21 | 4.320587E-22 |
| 5 | 0 | -1.104469E-04 | -3.780094E-06 | -6.167017E-08 | -1.300227E-09 | -2.982336E-11 | -7.112806E-13 | -1.737936E-14 | -4.316437E-16 | -1.084928E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.6048 | mm | 0.03 | printed | Figure 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is 0.2994 inch.
- The printed back focal length is 0.1449 inch (3.68 mm). It does not belong to light from infinity,
  for which the focus is at 0.1300 inch. An object 5.76 inches in front of the lens gives it, and
  then the image is sharp at the printed aperture. The object distance was calculated from the
  printed image distance.
- The first lens of the patent (figure 1) is not in LensAtlas: its aspheric terms are missing in the
  text.
- The patent counts a rear surface as positive when it bulges out. The signs were turned to the
  usual rule.
- The table was read by an AI from the text of the patent and traced before it was taken.
