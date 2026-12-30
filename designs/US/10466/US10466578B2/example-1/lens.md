# Projection system with a convex mirror in front, 17 lenses, f/2

- lens: US10466578B2/example-1
- source: US10466578B2
- example: Example 1, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 69.4
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle projector lens by Fujifilm from the patent "Projection optical system and projection
display device". A convex aspheric mirror nearest the screen turns the light back into 17 lenses,
which make a real image inside and then a second one on the display. The half field angle is 69.4
degrees. 5 surfaces are aspheric. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 127.096 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, object height in mm as (x, y): (0, 113), (0, 227), (0, 338.1).
- Image: the display, at the last thickness behind the last surface.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 19.4964 | -4.5505 | mirror |  |
| 2 | even asphere | -41.3373 | -0.6538 | 1.53158 / 55.08 |  |
| 3 | even asphere | -3.3397 | -4.6797 | air |  |
| 4 | sphere | 2.9832 | -3.6313 | 1.80518 / 25.42 |  |
| 5 | sphere | 7.1597 | -0.4994 | air |  |
| 6 | sphere | -25.9719 | -2.1383 | 1.89286 / 20.36 |  |
| 7 | sphere | 8.7961 | -0.9493 | air |  |
| 8 | sphere | -12.1924 | -1.9662 | 1.6516 / 58.55 |  |
| 9 | sphere | 5.7704 | -0.456 | 1.84666 / 23.78 |  |
| 10 | sphere | -5.1477 | -2.6631 | 1.53775 / 74.70 |  |
| 11 | sphere | 7.3726 | -1.8049 | air |  |
| 12 | even asphere | 4.9313 | -0.9909 | 1.51007 / 56.24 |  |
| 13 | even asphere | 4.1793 | -3.3856 | air |  |
| 14 | sphere | -7.172 | -2.2312 | 1.8 / 29.84 |  |
| 15 | sphere | -115.9821 | -3.8185 | air |  |
| 16 | sphere | 5.2549 | -0.5446 | 1.58913 / 61.13 |  |
| 17 | sphere | -7.813 | -2.4791 | air |  |
| 18 | sphere | -51.457 | -2.3199 | 1.7725 / 49.60 |  |
| 19 | sphere | 7.2478 | -5.9148 | air |  |
| 20 | sphere | -7.5632 | -2.095 | 1.788 / 47.32 |  |
| 21 | sphere | 6.969 | -0.3337 | 1.84666 / 23.78 |  |
| 22 | sphere | 46.6481 | -1.9306 | air |  |
| 23 | sphere | -2.4901 | -0.6822 | 1.80518 / 25.42 |  |
| 24 | sphere | -1.8379 | -0.8267 | air |  |
| 25 | sphere | infinity | -1.376 | air | stop |
| 26 | sphere | 2.2231 | -0.7962 | 1.62588 / 35.70 |  |
| 27 | sphere | -7.9627 | -1.3216 | 1.497 / 81.61 |  |
| 28 | sphere | 4.0139 | -0.1053 | air |  |
| 29 | sphere | 92.7904 | -1.7392 | 1.497 / 81.61 |  |
| 30 | sphere | 4.0283 | -0.2435 | air |  |
| 31 | sphere | -9.5845 | -0.9962 | 1.72916 / 54.68 |  |
| 32 | sphere | 152.3456 | -2.7026 | air |  |
| 33 | sphere | infinity | -5.8646 | 1.51633 / 64.14 | plane plate |
| 34 | sphere | infinity | 0.000122685 | air |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.6468482177 | -1.501030404624E-03 | 9.768646107915E-04 | -3.361988060752E-05 | -5.4776624179E-05 | 5.240918419781E-06 | 1.229918705327E-06 | -1.77401520067E-07 | -1.321446959589E-08 | 2.939507476279E-09 | 4.888399941398E-11 | -2.77038494695E-11 | 3.497668158758E-13 | 1.514847884985E-13 | -4.557796049357E-15 | -4.480740506852E-16 | 1.863726845198E-17 | 5.550148460603E-19 | -2.759145250815E-20 |
| 2 | 106.7727987217 | 1.32776567158E-01 | -3.691811030265E-01 | 2.401787218822E-01 | -4.562025809181E-03 | -7.050492972831E-02 | 2.425592962243E-02 | 8.767850018532E-03 | -6.369154908479E-03 | 6.997837199031E-06 | 7.451091518193E-04 | -1.138175774985E-04 | -4.189962500117E-05 | 1.199552949259E-05 | 7.593482102834E-07 | -5.225606853583E-07 | 2.294805043587E-08 | 8.564793616683E-09 | -8.532013360197E-10 |
| 3 | 0.0896660768 | 1.131913510215E-01 | -3.52522391358E-01 | 1.79110932433E-01 | 1.165803153364E-01 | -1.579114897989E-01 | 1.948030697406E-02 | 4.266429793852E-02 | -1.312795776927E-02 | -6.883554193968E-03 | 2.994717431046E-03 | 6.496764146345E-04 | -3.631324101141E-04 | -3.636598191804E-05 | 2.548276552361E-05 | 1.062749726204E-06 | -9.609789941744E-07 | -1.272047581428E-08 | 1.520987579422E-08 |
| 12 | 0 | 2.227492911325E-03 | -4.06387659279E-03 | -1.809673199911E-02 | 1.230988827127E-02 | 3.776167347919E-03 | -5.939568396606E-03 | 4.744229716872E-04 | 1.321466503168E-03 | -3.503591891641E-04 | -1.404436555611E-04 | 6.185277953832E-05 | 5.810197796232E-06 | -5.259712360923E-06 | 1.462856178957E-07 | 2.224591683839E-07 | -2.063563759948E-08 | -3.754854257202E-09 | 4.986968961128E-10 |
| 13 | 0 | 2.538013673743E-03 | -1.091035753319E-02 | -5.418878143466E-03 | 1.687216398111E-03 | 3.002681191533E-03 | -1.140765516621E-03 | -8.52391693508E-04 | 5.103860653863E-04 | 5.793545428653E-05 | -8.614487714219E-05 | 6.794921015464E-06 | 6.773547736541E-06 | -1.28704586529E-06 | -2.233404545603E-07 | 7.335655212592E-08 | 3.966046920239E-11 | -1.466292871897E-09 | 1.112789844347E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 2 |
| image | distance of the paraxial image from surface 32, with the glass plates counted as air (thickness divided by index) |  | 6.57 | mm | 0.02 | printed | Table 2, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light from the screen meets the system in the order of the table. The patent counts distances
  before the mirror as negative. Here all signs of radii, distances and aspheric terms are reversed,
  so that the light starts in the positive direction, as usual.
- The patent writes KA where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The light makes a real image inside the system. A usual sign rule makes the focal length negative.
  The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
