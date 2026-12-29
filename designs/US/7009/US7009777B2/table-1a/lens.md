# Wide-angle projection lens for a large liquid crystal panel, f = 182.5 mm, F/7

- lens: US7009777B2/table-1a
- source: US7009777B2
- example: example of table 1A, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 182.5
- f_number: 7.0
- half_field_deg: 44.3
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a flat projection television or monitor with a large liquid crystal panel (380 mm
diagonal), by 3M. It covers a full angle of about 89 degrees and is short and light for its focal
length, with plastic aspheres at both ends. The table runs from the screen to the panel. The large
Fresnel lens in front of the panel is not in the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 755.645 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.1886 | 6.5 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 2 | 34.7014 | 40.7 | air | asphere |
| 3 | 81.7806 | 7.5 | 1.83932 / 37.2 | S-LAH60 |
| 4 | 141.0022 | 20 | air |  |
| 5 | infinity | 15.85 | air | aperture stop |
| 6 | 200 | 21 | 1.73233 / 54.7 | S-LAL18 |
| 7 | -61.9734 | 4 | 1.65222 / 33.8 | SF2 |
| 8 | 1439.009 | 7.666 | air |  |
| 9 | -98.7976 | 4.5 | 1.53430 / 48.8 | S-TIL6 |
| 10 | -364.393 | 1 | air |  |
| 11 | -166.9567 | 12 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 12 | -67.8402 | 248.6242 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -9.652975 | 1.65914E-07 | 6.99128E-12 | -8.40763E-16 | -5.9322E-19 | 0 |
| 2 | -3.510827 | 2.99206E-06 | -1.05738E-09 | 3.98975E-13 | -4.78825E-17 | -4.31913E-21 |
| 11 | 1.234806 | 2.87799E-07 | 7.15829E-10 | 4.89699E-14 | -1.62473E-17 | -1.38044E-20 |
| 12 | -1.276786 | 3.11936E-07 | 2.50748E-10 | 4.88367E-13 | -7.89197E-17 | -2.02647E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length without the Fresnel lens |  | 182.5 | mm | 0.93 | printed | Table 1A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Fresnel lens, the polarizer and the cover glass in front of the panel are left out. The patent
  says that they are not part of the projection lens, and a Fresnel surface has no simple form in
  this format. It is a flat plate of 2.4 mm acrylic with a focal length of about 283 mm, 226.119 mm
  behind the last surface.
- With these parts the calculated focal length is 200.96 mm (printed 201.2) and the magnification
  -0.2462 (printed 1/4.06 = -0.2463). So the whole table was checked. Without them the image is
  larger and a few mm closer.
- The patent names the glasses (Ohara names). Their indices come from the formulas of the makers in
  the refractiveindex.info data, at the e line. 1.4938 is used for acrylic, its usual value at this
  line. The wavelength of the patent is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
