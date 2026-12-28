# Miniature camera lens, 6 elements, 4.044 mm, f/2

- lens: US10795127B2/embodiment-2
- source: US10795127B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.044
- f_number: 2
- half_field_deg: 40.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.044 mm at f/2, with a half field of
40.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.163 | air | stop in the patent, stop |
| 2 | 2.979 | 0.243 | 1.5033 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.622 | 0.046 | air | 2 in the patent, asphere |
| 4 | 2.985 | 0.645 | 1.683 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 15.464 | 0.039 | air | 4 in the patent, asphere |
| 6 | 5.168 | 0.249 | 1.71 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.741 | 0.266 | air | 6 in the patent, asphere |
| 8 | 7.079 | 0.468 | 1.71 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -11.945 | 0.517 | air | 8 in the patent, asphere |
| 10 | -3.854 | 0.289 | 1.6232 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -9.118 | 0.403 | air | 10 in the patent, asphere |
| 12 | 1.658 | 0.918 | 1.5853 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.430748 | 0.511 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.504 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.9276 | 1.7491205E-02 | 7.21157E-04 | -1.7767864E-02 | 1.1545311E-02 | -1.0380593E-02 | 4.308664E-03 | -1.435027E-03 |
| 3 | 7.9346 | 1.1939991E-02 | -4.3149419E-02 | 3.4884898E-02 | 3.261865E-03 | -1.4351624E-02 | 2.506298E-03 | -4.035901E-03 |
| 4 | 1.1067 | 1.2793029E-02 | -3.5569695E-02 | 7.467149E-03 | 4.0000331E-02 | -2.7813404E-02 | -1.494591E-03 | 1.501186E-03 |
| 5 | -164.13 | -3.7704778E-02 | 1.4728202E-02 | -1.3301015E-01 | 7.1804685E-02 | 1.5495705E-02 | -1.3338654E-02 | 8.8352E-04 |
| 6 | 0.076024 | -1.275306E-01 | -3.82357E-04 | -3.9769817E-02 | -3.387677E-02 | 8.698492E-02 | -3.1243338E-02 | 1.758881E-03 |
| 7 | -10.587 | -3.464754E-02 | 2.2136472E-02 | -1.3232742E-01 | 1.9800965E-01 | -1.2984569E-01 | 3.1636754E-02 | -4.85449E-05 |
| 8 | -43.325 | -5.804022E-03 | -1.9470702E-02 | 6.561118E-02 | -5.6339749E-02 | -1.906965E-03 | 2.4834596E-02 | -9.666695E-03 |
| 9 | -225.66 | -5.49284E-04 | -7.3992664E-02 | 1.2645829E-01 | -9.6854653E-02 | 4.2237491E-02 | -6.757718E-03 | -3.0909E-04 |
| 10 | -23.889 | 1.4046571E-01 | -2.9000278E-01 | 3.9334249E-01 | -4.387752E-01 | 3.0504462E-01 | -1.1594122E-01 | 1.8012643E-02 |
| 11 | -947.44 | -8.2247869E-02 | 2.0020739E-01 | -2.6258026E-01 | 1.7478057E-01 | -6.5098577E-02 | 1.27E-02 | -9.95E-04 |
| 12 | -4.55 | -8.2247869E-02 | 2.7832423E-02 | -3.679877E-03 | 2.57875E-05 | 4.98E-05 | 3.51E-06 | -1.12E-06 |
| 13 | -3.5563 | -1.2350146E-01 | 1.7772789E-02 | -2.701161E-03 | 1.75829E-04 | 2.4E-06 | -6.54E-07 | 1.73E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.044 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.97 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
