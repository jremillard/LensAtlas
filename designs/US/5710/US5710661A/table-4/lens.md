# Infrared lens system that sees a small part of a panorama enlarged, second version, 3 to 5 µm, 1.6 inch F/2

- lens: US5710661A/table-4
- source: US5710661A
- example: Table 4, in text.md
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

The enlarged view of the second panorama camera for heat radiation. Three lenses in front form an
image, and seven lenses behind the holes in two mirrors send it to a cooled detector.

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
| 1 | 247.95353 | 7.62 | 2.4332 | zinc selenide |
| 2 | -729.38894 | 110.133892 | air | asphere |
| 3 | 82.955892 | 2.54 | 2.252 | zinc sulfide |
| 4 | 24.831802 | 65.12814 | air |  |
| 5 | 52.947824 | 5.08 | 2.4332 | zinc selenide |
| 6 | 129.691892 | 161.767266 | air |  |
| 7 | 159.960564 | 12.7 | 2.4332 | zinc selenide |
| 8 | -62.353952 | 6.602273 | air | asphere |
| 9 | -79.675228 | 2.54 | 1.4097 | calcium fluoride |
| 10 | 47.066454 | 102.625398 | air |  |
| 11 | 130.09118 | 12.7 | 2.4332 | zinc selenide |
| 12 | -79.374746 | 18.615762 | air | asphere |
| 13 | -32.13862 | 2.54 | 1.4097 | calcium fluoride |
| 14 | 38.908228 | 2.27838 | air |  |
| 15 | -124.997464 | 2.54 | 2.252 | zinc sulfide |
| 16 | 73.69302 | 50.446432 | air | asphere |
| 17 | 34.234628 | 5.08 | 2.4332 | zinc selenide |
| 18 | -111.422688 | 1.23444 | air | asphere |
| 19 | -76.557124 | 2.54 | 2.252 | zinc sulfide |
| 20 | -1149.6421 | 5.599227 | air | asphere |
| 21 | infinity | 25.4 | air | stop, cold iris |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.03288E-08 | 1.286383E-11 | -8.781947E-15 | 0 |
| 8 | 0 | 2.410438E-06 | -1.551227E-09 | 1.554067E-12 | -6.317443E-16 |
| 12 | 0 | 3.698039E-06 | -4.152369E-09 | 4.04644E-12 | -1.756613E-15 |
| 16 | 0 | -1.411296E-05 | 1.010757E-07 | -6.708733E-10 | 2.111344E-12 |
| 18 | 0 | 9.824823E-07 | -1.017094E-08 | -9.98415E-12 | 2.237647E-13 |
| 20 | 0 | 6.102985E-06 | 4.596928E-09 | 1.913262E-10 | -1.462943E-12 |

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
