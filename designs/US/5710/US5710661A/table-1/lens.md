# Infrared lens system that sees a small part of a panorama enlarged, 3 to 5 µm, 1.6 inch F/2

- lens: US5710661A/table-1
- source: US5710661A
- example: Table 1, in text.md
- type: infrared lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.64
- f_number: 2.0
- half_field_deg: 1.5
- wavelength_um: 4.0
- reading: AI

## Description

A camera lens for heat radiation with two views at once: the whole horizon by a curved mirror and,
through a hole in the mirror, a small enlarged part. This file is the enlarged part. Three lenses in
front form an image, and seven lenses behind the hole send it to a cooled detector.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 4 µm, from published data, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Aperture: 12.7 mm diameter at the stop.
- Field: image heights up to 1.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.055382 | 7.62 | 2.4332 | zinc selenide |
| 2 | 304.04816 | 109.66323 | air | asphere |
| 3 | -98.43262 | 2.54 | 2.252 | zinc sulfide, asphere |
| 4 | 57.96788 | 78.299056 | air |  |
| 5 | -122.156982 | 5.08 | 2.4332 | zinc selenide |
| 6 | -62.113922 | 235.224498 | air |  |
| 7 | 166.892478 | 12.7 | 2.4332 | zinc selenide |
| 8 | -63.664592 | 11.227968 | air | asphere |
| 9 | -97.636838 | 2.54 | 1.4097 | calcium fluoride |
| 10 | 32.991044 | 100.282248 | air |  |
| 11 | 113.675414 | 12.7 | 2.4332 | zinc selenide |
| 12 | -75.781916 | 18.208904 | air | asphere |
| 13 | -25.50922 | 2.54 | 1.4097 | calcium fluoride |
| 14 | 27.8638 | 2.734285 | air |  |
| 15 | -114.555016 | 2.54 | 2.252 | zinc sulfide |
| 16 | 70.495668 | 50.920142 | air | asphere |
| 17 | 34.160714 | 5.08 | 2.4332 | zinc selenide |
| 18 | -110.602014 | 1.23444 | air | asphere |
| 19 | -76.712572 | 2.54 | 2.252 | zinc sulfide |
| 20 | -1206.67018 | 5.977306 | air | asphere |
| 21 | infinity | 25.4 | air | stop, cold iris |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.913201E-08 | 2.099831E-10 | -2.360423E-13 | 9.930657E-17 |
| 3 | 0 | -2.538588E-06 | 1.911036E-07 | -1.079446E-09 | 0 |
| 8 | 0 | 2.691147E-06 | -1.522851E-09 | 1.137695E-12 | -3.522315E-16 |
| 12 | 0 | 4.119103E-06 | -4.199662E-09 | 2.976186E-12 | -8.726252E-16 |
| 16 | 0 | -2.038376E-05 | 8.393839E-08 | -3.964191E-10 | 4.129972E-13 |
| 18 | 0 | 1.043506E-06 | -9.458699E-09 | -1.388398E-11 | 2.469938E-13 |
| 20 | 0 | 6.187808E-06 | 3.887525E-09 | 1.918247E-10 | -1.514982E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.64 | mm | 2.3 | printed | 1.60 inch |
| bf | image distance |  | 25.4 | mm | 0.06 | printed | 1 inch |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is in inches and starts at the detector. Here it is turned around, light enters from the
  scene, and all lengths are in mm (1 inch = 25.4 mm). Dummy planes in air are joined.
- The patent prints no index. Published values at 4 µm are used: zinc sulfide 2.2520, zinc selenide
  2.4332, calcium fluoride 1.4097. With them the image falls within 0.05 mm of the detector.
- The iris is 1 inch in front of the detector, so F/2 means a diameter of 0.5 inch.
- The focal length in the center is 1.65 to 1.68 inch; printed is 1.60. The image height is 1.02 mm
  for the printed half field of 1.5 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
