# Wide-angle projection lens for a large liquid crystal panel, f = 184.3 mm, F/7

- lens: US7009777B2/table-2
- source: US7009777B2
- example: example of table 2, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 184.3
- f_number: 7.0
- half_field_deg: 43.9
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a flat projection television or monitor with a large liquid crystal panel (380 mm
diagonal), by 3M. It covers a full angle of about 88 degrees and is short and light for its focal
length, with plastic aspheres at both ends. The table runs from the screen to the panel. The large
Fresnel lens in front of the panel is not in the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 774.45 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.20524 | 5.1 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 2 | 37.20784 | 32.632 | air | asphere |
| 3 | 95.93437 | 5.5 | 1.83932 / 37.2 | S-LAH60 |
| 4 | 251.52 | 19.681 | air |  |
| 5 | infinity | 10.429 | air | aperture stop |
| 6 | 979.7522 | 23.5 | 1.73233 / 54.7 | S-LAL18 |
| 7 | -44.88326 | 5.7 | 1.65222 / 33.8 | SF2 |
| 8 | -235.6447 | 10.857 | air |  |
| 9 | -64.30484 | 13.5 | 1.53430 / 48.8 | S-TIL6 |
| 10 | -167.2056 | 4 | air |  |
| 11 | -94.85293 | 13 | 1.4938 / 57.2 | acrylic plastic, asphere |
| 12 | -56.846052 | 233.7484 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -18.36055 | 0 | 0 | 0 | 0 | 0 |
| 2 | -5.93669 | 3.02566E-06 | -1.56956E-09 | 5.84265E-13 | -9.93927E-17 | 3.9994E-21 |
| 11 | 1.62343 | -2.02186E-07 | 1.0566E-09 | -8.30212E-14 | 9.48857E-18 | -4.85877E-21 |
| 12 | -0.69378 | -9.81953E-08 | 9.5025E-11 | 4.1016E-13 | -4.94773E-17 | -1.01177E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length without the Fresnel lens |  | 184.3 | mm | 1.15 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance from the last surface to the Fresnel lens is printed as 13.000, a repeat of the
  number above it. The printed front vertex distance 380.1 less the lens length 143.9 and the parts
  in front of the panel gives 213.7 mm. With it the magnification is as printed.
- The Fresnel lens, the polarizer and the cover glass in front of the panel are left out. The patent
  says that they are not part of the projection lens, and a Fresnel surface has no simple form in
  this format. It is a flat plate of 2.4 mm acrylic with a focal length of about 308 mm, 213.7 mm
  behind the last surface.
- With these parts the calculated focal length is 202.75 mm (printed 202.6) and the magnification
  -0.2469 (printed 1/4.06 = -0.2463). So the whole table was checked. Without them the image is
  larger and a few mm closer.
- The patent names the glasses (Ohara names). Their indices come from the formulas of the makers in
  the refractiveindex.info data, at the e line. 1.4938 is used for acrylic, its usual value at this
  line. The wavelength of the patent is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
