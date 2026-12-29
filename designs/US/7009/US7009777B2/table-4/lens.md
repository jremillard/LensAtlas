# Wide-angle projection lens for a large liquid crystal panel, f = 132.9 mm, F/6

- lens: US7009777B2/table-4
- source: US7009777B2
- example: example of table 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 132.9
- f_number: 6.0
- half_field_deg: 42.25
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a flat projection television or monitor with a large liquid crystal panel (250 mm
diagonal), by 3M. It covers a full angle of about 84 degrees and is short and light for its focal
length, with plastic aspheres at both ends. The table runs from the screen to the panel. The large
Fresnel lens in front of the panel is not in the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 688.803 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.119 | 6 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 2 | 42.073 | 15.001 | air | asphere |
| 3 | 61.917 | 3.646 | 1.83932 / 37.2 | S-LAH60 |
| 4 | 141.092 | 12.183 | air |  |
| 5 | infinity | 11.218 | air | aperture stop |
| 6 | 72.675 | 16 | 1.60520 / 65.4 | S-PHM53 |
| 7 | -41.905 | 2.5 | 1.65802 / 39.7 | BPH5 |
| 8 | 254.366 | 6.688 | air |  |
| 9 | -48.272 | 13.225 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 10 | -39.553 | 171.236 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.8859E-07 | -1.29138E-09 | 9.50012E-13 | -2.91143E-16 |
| 2 | -4.852427 | 8.58791E-06 | -8.95905E-09 | 7.58528E-12 | -3.47633E-15 |
| 9 | -12.10046 | -1.11633E-05 | 2.09397E-08 | -8.82767E-12 | -5.79639E-16 |
| 10 | -0.632851 | 1.89526E-06 | -1.211E-09 | 1.07489E-11 | -5.5247E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length without the Fresnel lens |  | 132.9 | mm | 0.53 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Fresnel lens, the polarizer and the cover glass in front of the panel are left out. The patent
  says that they are not part of the projection lens, and a Fresnel surface has no simple form in
  this format. It is a flat plate of 2 mm acrylic with a focal length of about 204 mm, 153.485 mm
  behind the last surface.
- The Fresnel surface is printed as flat with a number in the column k. This number is the r^2 term
  of the surface: with it the focal length and the magnification come out as printed.
- With these parts the calculated focal length is 141.49 mm (printed 143.8) and the magnification
  -0.1972 (printed 1/5.00 = -0.2000). So the whole table was checked. Without them the image is
  larger and a few mm closer.
- The patent names the glasses (Ohara names). Their indices come from the formulas of the makers in
  the refractiveindex.info data, at the e line. 1.4938 is used for acrylic, its usual value at this
  line. The wavelength of the patent is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
