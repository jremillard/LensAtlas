# Infrared panorama camera with a convex mirror, 3 to 5 µm, 360 degrees around, F/2

- lens: US5710661A/table-2
- source: US5710661A
- example: Table 2, in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.0
- wavelength_um: 4.0
- reading: AI

## Description

A camera for heat radiation that sees the whole horizon at once. A convex mirror of hyperbolic shape
gathers the light from all around, and seven lenses image it as a ring on a cooled detector. The
center of the picture, the hole in the mirror, is used for an enlarged view.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 4 µm, from published data, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: 12.7 mm diameter at the stop.
- Field: image heights up to 4.83.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 10.381691 | -198.037704 | mirror |  |
| 2 | sphere | -166.892478 | -12.7 | 2.4332 | zinc selenide |
| 3 | even asphere | 63.664592 | -11.227968 | air |  |
| 4 | sphere | 97.636838 | -2.54 | 1.4097 | calcium fluoride |
| 5 | sphere | -32.991044 | -100.282248 | air |  |
| 6 | sphere | -113.675414 | -12.7 | 2.4332 | zinc selenide |
| 7 | even asphere | 75.781916 | -18.208904 | air |  |
| 8 | sphere | 25.50922 | -2.54 | 1.4097 | calcium fluoride |
| 9 | sphere | -27.8638 | -2.734285 | air |  |
| 10 | sphere | 114.555016 | -2.54 | 2.252 | zinc sulfide |
| 11 | even asphere | -70.495668 | -50.920142 | air |  |
| 12 | sphere | -34.160714 | -5.08 | 2.4332 | zinc selenide |
| 13 | even asphere | 110.602014 | -1.23444 | air |  |
| 14 | sphere | 76.712572 | -2.54 | 2.252 | zinc sulfide |
| 15 | even asphere | 1206.67018 | -5.977306 | air |  |
| 16 | sphere | infinity | -25.4 | air | stop, cold iris |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.8709 | 4.582883E-08 | 5.760348E-12 | 8.034235E-18 | -3.226895E-20 |
| 3 | 0 | -2.691147E-06 | 1.522851E-09 | -1.137695E-12 | 3.522315E-16 |
| 7 | 0 | -4.119103E-06 | 4.199662E-09 | -2.976186E-12 | 8.726252E-16 |
| 11 | 0 | 2.038376E-05 | -8.393839E-08 | 3.964191E-10 | -4.129972E-13 |
| 13 | 0 | -1.043506E-06 | 9.458699E-09 | 1.388398E-11 | -2.469938E-13 |
| 15 | 0 | -6.187808E-06 | -3.887525E-09 | -1.918247E-10 | 1.514982E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | -25.4 | mm | 0.06 | printed | 1 inch |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is in inches and starts at the detector. Here it is turned around, light enters from the
  scene, and all lengths are in mm (1 inch = 25.4 mm). Dummy planes in air are joined.
- The patent prints no index. Published values at 4 µm are used: zinc sulfide 2.2520, zinc selenide
  2.4332, calcium fluoride 1.4097. With them the image falls within 0.05 mm of the detector.
- The iris is 1 inch in front of the detector, so F/2 means a diameter of 0.5 inch.
- Rays traced back from the detector: 0.05 inch from the center belongs to 3 degrees below the
  horizon and 0.19 inch to 35 degrees above it. The text prints -5 to +35 degrees.
- Only a ring of the picture is used. The printed focal length of 0.20 inch is the image height per
  angle in this ring, not that of rays near the axis.
- The image height is half of the 480 pixels of 0.0008 inch.
- The table was read by an AI from the text of the patent and traced before it was taken.
